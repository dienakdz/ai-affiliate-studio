"""Frame composition for local source clips and timed Vietnamese captions."""

import math
import os
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps


def caption_font(requested):
    candidates = [
        Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "arialbd.ttf",
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ]
    path = requested or next((p for p in candidates if p.is_file()), None)
    if path is None or not path.is_file():
        raise ValueError("Specify --font with a font that supports Vietnamese.")
    return str(path)


def caption_card(text, font, size, width):
    font = ImageFont.truetype(font, size)
    words = text.split()
    lines = [" ".join(words)]
    if font.getlength(lines[0]) > width:
        choices = []
        for split in range(1, len(words)):
            first, second = " ".join(words[:split]), " ".join(words[split:])
            first_width, second_width = font.getlength(first), font.getlength(second)
            if max(first_width, second_width) <= width:
                choices.append((abs(first_width - second_width), [first, second]))
        if not choices:
            raise ValueError(f"Caption needs a shorter phrase: {text}")
        _, lines = min(choices)
    if not words:
        raise ValueError("Caption text is empty.")
    padding_x, padding_y = 20, 12
    ascent, descent = font.getmetrics()
    line_height = ascent + descent
    w = math.ceil(max(font.getlength(line) for line in lines)) + 2 * padding_x
    h = line_height * len(lines) + 2 * padding_y
    surface = Image.new("RGBA", (w, h))
    draw = ImageDraw.Draw(surface)
    draw.rounded_rectangle((0, 0, w - 1, h - 1), radius=12, fill=(12, 12, 12, 226))
    for i, line in enumerate(lines):
        draw.text((w / 2, padding_y + ascent + i * line_height), line, font=font, anchor="ms", fill="white")
    return np.asarray(surface)


def overlay(frame, card, left, top):
    height, width = card.shape[:2]
    target = frame[top:top + height, left:left + width]
    alpha = card[:, :, 3:4].astype(np.uint16)
    colors = card[:, :, :3][:, :, ::-1].astype(np.uint16)
    target[:] = (colors * alpha + target.astype(np.uint16) * (255 - alpha) + 127) // 255


def fit(frame, size):
    width, height = size
    source_height, source_width = frame.shape[:2]
    if (source_width, source_height) == size:
        return frame.copy()
    factor = min(width / source_width, height / source_height)
    scaled = (round(source_width * factor), round(source_height * factor))
    x = (width - scaled[0]) // 2
    y = (height - scaled[1]) // 2
    result = np.zeros((height, width, 3), dtype=np.uint8)
    result[y:y + scaled[1], x:x + scaled[0]] = cv2.resize(
        frame, scaled, interpolation=cv2.INTER_AREA if factor < 1 else cv2.INTER_LINEAR
    )
    return result


def motion_frames(path, trim, count, fps, size):
    capture = cv2.VideoCapture(str(path), cv2.CAP_FFMPEG)
    try:
        source_fps = capture.get(cv2.CAP_PROP_FPS)
        if not capture.isOpened() or not math.isfinite(source_fps) or source_fps <= 0:
            raise ValueError(f"Cannot decode video clip {path.name}.")
        start = math.floor(trim * source_fps)
        if start and not capture.set(cv2.CAP_PROP_POS_FRAMES, start):
            raise ValueError(f"Cannot seek to the trim point in {path.name}.")
        current = start - 1
        image = None
        for index in range(count):
            desired = math.floor((trim + index / fps) * source_fps + 1e-6)
            while current < desired:
                ok, decoded = capture.read()
                if not ok:
                    if index == count - 1 and desired - current == 1 and image is not None:
                        break
                    raise ValueError(f"{path.name} ends before the planned cut. Shorten the shot or supply a longer clip.")
                image = decoded
                current += 1
            yield fit(image, size)
    finally:
        capture.release()


def still_frames(path, count, size):
    with Image.open(path) as image:
        source = np.asarray(ImageOps.exif_transpose(image).convert("RGB"))[:, :, ::-1]
    frame = fit(source, size)
    for _ in range(count):
        yield frame.copy()


def render_frames(output, scenes, inputs, font_path, disclosure, mode, size, fps):
    font = caption_font(font_path)
    width, height = size
    label_size = 22 if mode == "agent_rendered" else 16
    label = caption_card(disclosure, font, label_size, width - 130) if disclosure else None
    writer = cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), fps, size)
    if not writer.isOpened():
        writer.release()
        raise ValueError("OpenCV could not create an MP4 intermediate.")
    try:
        for (scene, cues), source in zip(scenes, inputs, strict=True):
            cards = [(cue, caption_card(cue["text"], font, 36, width - 150)) for cue in cues]
            caption_bottom = round(height * scene.get("caption_bottom", 0.80))
            if not max(card.shape[0] for _, card in cards) <= caption_bottom <= height:
                raise ValueError(f"{scene['id']}: caption position is outside the picture.")
            count = round(scene["seconds"] * fps)
            if mode == "agent_rendered":
                frames = source.frames(count, fps)
            elif mode == "animatic":
                if not source.is_file():
                    raise ValueError(f"Missing asset: {source}")
                frames = still_frames(source, count, size)
            else:
                frames = motion_frames(source, scene.get("trim_in", 0), count, fps, size)
            with_frame = 0
            for index, frame in enumerate(frames):
                if label is not None:
                    overlay(frame, label, round(width * 0.05), round(height * 0.048))
                time = index / fps
                for cue, card in cards:
                    if cue["start"] <= time < cue["end"]:
                        overlay(frame, card, (width - card.shape[1]) // 2, caption_bottom - card.shape[0])
                        break
                writer.write(frame)
                with_frame += 1
            if with_frame != count:
                raise ValueError(f"{scene['id']} could not supply every output frame.")
            print(f"{scene['id']}: {count} frames", flush=True)
    finally:
        writer.release()
