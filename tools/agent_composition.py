"""Render layered 2D scenes from local stills and timed graphics."""

import math
from dataclasses import dataclass

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps


IMAGE_SOURCES = {"ai_image", "product_photo", "original_artwork", "licensed_image"}
DEFAULT_KEYFRAMES = ((0, 0, 0, 1, 1),)


def rectangle(values):
    x, y, width, height = values
    if any(type(value) is not int for value in values) or min(width, height) < 1:
        raise ValueError("Rectangles use integer x, y, width and height with positive dimensions.")
    return x, y, width, height


def keyframes(values, seconds):
    previous = -1
    for time, x, y, scale, opacity in values:
        if not all(map(math.isfinite, (time, x, y, scale, opacity))):
            raise ValueError("Layer keyframes must be finite.")
        if not 0 <= time <= seconds or time <= previous or scale <= 0 or not 0 <= opacity <= 1:
            raise ValueError("Use increasing keyframe times within the shot, positive scale and opacity 0–1.")
        previous = time
    if not values:
        raise ValueError("A layer with keyframes needs at least one entry.")
    return values


def transform_at(keys, time):
    for first, second in zip(keys, keys[1:]):
        if time <= second[0]:
            progress = max(0, (time - first[0]) / (second[0] - first[0]))
            eased = progress * progress * (3 - 2 * progress)
            return tuple(a + (b - a) * eased for a, b in zip(first[1:], second[1:], strict=True))
    return keys[-1][1:]


def image_sprite(layer, size, resolve_asset):
    if layer.get("source_kind") not in IMAGE_SOURCES:
        raise ValueError("Image layers require an identified source_kind.")
    path = resolve_asset(layer["path"])
    with Image.open(path) as original:
        source = ImageOps.exif_transpose(original).convert("RGBA")
    if "crop" in layer:
        left, top, right, bottom = layer["crop"]
        if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
            raise ValueError("Image crop uses normalized left, top, right and bottom edges.")
        source = source.crop((left * source.width, top * source.height, right * source.width, bottom * source.height))
    fit = layer.get("fit", "cover")
    if fit == "cover":
        return ImageOps.fit(source, size, method=Image.Resampling.LANCZOS)
    if fit != "contain":
        raise ValueError("Image fit must be cover or contain.")
    sprite = Image.new("RGBA", size)
    image = ImageOps.contain(source, size, method=Image.Resampling.LANCZOS)
    sprite.alpha_composite(image, ((sprite.width - image.width) // 2, (sprite.height - image.height) // 2))
    return sprite


def text_sprite(layer, size, font_path):
    text = layer["text"]
    if not text.strip():
        raise ValueError("Text layers need visible copy.")
    font = ImageFont.truetype(font_path, layer["font_size"])
    sprite = Image.new("RGBA", size)
    draw = ImageDraw.Draw(sprite)
    align = layer.get("align", "left")
    if align not in {"left", "center", "right"}:
        raise ValueError("Text alignment must be left, center or right.")
    spacing = layer.get("line_spacing", 8)
    left, top, right, bottom = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing, align=align)
    width, height = right - left, bottom - top
    if width > size[0] or height > size[1]:
        raise ValueError(f"Text does not fit its rectangle: {text}")
    padding = size[0] - width
    offset = {"left": 0, "center": padding // 2, "right": padding}[align]
    draw.multiline_text((offset - left, -top), text, font=font, fill=layer["color"], spacing=spacing, align=align)
    return sprite


@dataclass
class Layer:
    sprite: Image.Image
    origin: tuple
    clip: tuple
    keys: list | tuple
    kind: str
    source_kind: str | None

    def draw(self, canvas, time):
        dx, dy, scale, opacity = transform_at(self.keys, time)
        if opacity <= 0:
            return
        x, y = round(self.origin[0] + dx), round(self.origin[1] + dy)
        width, height = (max(1, round(extent * scale)) for extent in self.sprite.size)
        clip_x, clip_y, clip_width, clip_height = self.clip
        left, top = max(0, x, clip_x), max(0, y, clip_y)
        right = min(canvas.width, x + width, clip_x + clip_width)
        bottom = min(canvas.height, y + height, clip_y + clip_height)
        if right <= left or bottom <= top:
            return
        sprite = self.sprite
        if (width, height) != sprite.size:
            sprite = sprite.resize((width, height), Image.Resampling.BICUBIC)
        piece = sprite.crop((left - x, top - y, right - x, bottom - y))
        if opacity < 1:
            piece.putalpha(piece.getchannel("A").point(lambda value: round(value * opacity)))
        canvas.alpha_composite(piece, (left, top))


@dataclass
class Composition:
    size: tuple
    background: str
    layers: list[Layer]

    def frames(self, count, fps):
        for index in range(count):
            canvas = Image.new("RGBA", self.size, self.background)
            for layer in self.layers:
                layer.draw(canvas, index / fps)
            yield cv2.cvtColor(np.asarray(canvas), cv2.COLOR_RGBA2BGR)


def prepare_composition(scene, size, font_path, resolve_asset):
    layout = scene["layout"]
    background = layout.get("background", "#151311")
    Image.new("RGBA", (1, 1), background)
    layers = []
    for layer in layout["layers"]:
        kind = layer["type"]
        x, y, width, height = rectangle(layer["rect"])
        sprite_size = (width, height)
        keys = keyframes(layer.get("keyframes", DEFAULT_KEYFRAMES), scene["seconds"])
        clip = rectangle(layer.get("clip", (0, 0, *size)))
        if kind == "image":
            sprite = image_sprite(layer, sprite_size, resolve_asset)
        elif kind == "text":
            sprite = text_sprite(layer, sprite_size, font_path)
        elif kind == "panel":
            sprite = Image.new("RGBA", sprite_size, layer["color"])
        else:
            raise ValueError(f"Unknown composition layer type: {kind}")
        layers.append(Layer(sprite, (x, y), clip, keys, kind, layer.get("source_kind")))
    if not layers:
        raise ValueError(f"{scene['id']}: provide a layered composition.")
    return Composition(size, background, layers)


def prepare_compositions(scenes, size, font_path, resolve_asset):
    compositions = [prepare_composition(scene, size, font_path, resolve_asset) for scene in scenes]
    layers = [layer for composition in compositions for layer in composition.layers]
    kinds = {layer.source_kind for layer in layers if layer.kind == "image"}
    if not kinds:
        raise ValueError("Provide at least one documented product or creative image layer.")
    if not any(
        layer.kind != "image" and any(key[1:] != layer.keys[0][1:] for key in layer.keys[1:])
        for layer in layers
    ):
        raise ValueError("Animate a graphic or text layer to give the composition a beat beyond image pans.")
    return compositions, kinds
