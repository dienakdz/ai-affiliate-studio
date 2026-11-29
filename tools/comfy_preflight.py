"""Inspect a ComfyUI API graph and optionally compare it with installed node choices."""

import argparse
import json
from pathlib import Path


MODEL_EXTENSIONS = {".safetensors", ".sft", ".ckpt", ".pt", ".pth", ".gguf", ".onnx", ".bin"}


def graph_nodes(data):
    graph = data.get("prompt", data)
    if not isinstance(graph, dict) or not graph or not all(
        isinstance(node, dict) and isinstance(node.get("class_type"), str)
        and isinstance(node.get("inputs"), dict) for node in graph.values()
    ):
        raise ValueError("Use a ComfyUI API-format graph, not a Studio UI workflow.")
    return graph


def choices(node_info, field):
    categories = node_info.get("input", {})
    schema = categories.get("required", {}).get(field) or categories.get("optional", {}).get(field)
    if not schema:
        return None
    if isinstance(schema[0], list):
        return schema[0]
    if schema[0] == "COMBO" and len(schema) > 1:
        return schema[1].get("options")
    return None


def inspect(graph, object_info):
    classes = sorted({node["class_type"] for node in graph.values()})
    missing_nodes = [] if object_info is None else [kind for kind in classes if kind not in object_info]
    models = []
    for node_id, node in graph.items():
        kind = node["class_type"]
        for field, value in node["inputs"].items():
            if not isinstance(value, str) or Path(value).suffix.lower() not in MODEL_EXTENSIONS:
                continue
            offered = None if object_info is None else choices(object_info.get(kind, {}), field)
            status = "unchecked" if offered is None else ("listed" if value in offered else "missing")
            models.append({"node": node_id, "class_type": kind, "input": field, "file": value, "status": status})
    return {
        "node_types": classes,
        "missing_node_types": missing_nodes,
        "literal_model_inputs": models,
        "runtime_checked": object_info is not None,
        "note": "Dynamic inputs and loader paths without enumerated choices need a separate check.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("--object-info", type=Path, help="Saved GET /object_info response from the target runtime")
    args = parser.parse_args()
    try:
        data = json.loads(args.graph.read_text(encoding="utf-8-sig"))
        info = json.loads(args.object_info.read_text(encoding="utf-8-sig")) if args.object_info else None
        result = inspect(graph_nodes(data), info)
    except (OSError, ValueError, TypeError, AttributeError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(json.dumps(result, indent=2))
    if result["missing_node_types"] or any(model["status"] == "missing" for model in result["literal_model_inputs"]):
        parser.exit(1)


if __name__ == "__main__":
    main()
