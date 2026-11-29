# Motion model execution and handoff

Use this for Mode B. [Mode A](agent-render.md) uses local programmatic animation and skips the video model. A provider is a job decision, not a studio dependency.

## Select a compatible route

1. Pick image-to-video when exact SKU details matter. Use an approved start frame and one observable action. Pick text-to-video for a scene without an identity-sensitive starting view. Write a full shot description including the subject, environment, camera and intended hold. Reserve fast motion or a second reference frame for a model tested on that control.
2. Inspect native tools and existing subscriptions. Use an authorized account UI or connected integration with a supported mode, ratio and duration. Check export availability, markings and the displayed quota. [Gemini Apps](https://support.google.com/gemini/answer/16126339?hl=en) and [Google Flow](https://support.google.com/flow/answer/16353334?hl=en) are optional candidates. A subscription name does not establish account entitlement or API access.
3. For an approved ComfyUI target, use a known model-and-workflow pair. Inventory the exact graph, node packs, checkpoints, text encoder and VAE. Verify disk, GPU, platform, precision, model license and actual required node versions before install. Use the graph preflight below, then run a single low-cost diagnostic before longer or repeated clips. Open weights have their own terms.
4. Choose one diagnostic shot whose acceptance can be checked quickly. Keep the original output and log model, provider, input revision, settings, prompt, take and usable duration. Preserve watermarks and review the current clip before rendering. Review motion and SKU fidelity independently.

The [execution comparison](../../../../docs/VIDEO_EXECUTION.md) lists the inspected workflows and workstation limits.

## ComfyUI graph preflight

Inspect a trusted API-format graph on disk. This step uses Python only and reads literal model references.

```powershell
python tools/comfy_preflight.py path/to/shot.api.json
```

If you already have an approved local ComfyUI runtime, save its `GET /object_info` response and compare advertised node and model options.

```powershell
Invoke-RestMethod 'http://127.0.0.1:8188/object_info' |
  ConvertTo-Json -Depth 100 |
  Set-Content -Encoding utf8 object-info.json
python tools/comfy_preflight.py path/to/shot.api.json --object-info object-info.json
```

Check dynamic paths and loader options the snapshot does not expose. Passing inventory is a prerequisite to a render test. Submit through the installed UI or documented API of the approved target, then import the original MP4 as `ai_video`.

## If a route is blocked

Finish evidence, script, still review, narration, captions and delivery copy independently. Record the provider under consideration and prepare one handoff with exact approved start images where applicable, prompts, clip settings, destination and required provenance. Run `studio.py handoff` for missing clips. Change providers when a measured capability, fidelity issue or account access makes that useful. Preserve approved takes while changing route for unfinished shots.

When files arrive, review the actual output and usable trim before acceptance. If the requested result requires genuine action, leave Mode B pending until a model supplies the remaining clips. A separately requested Mode A edit can use the same evidence and timing with its own manifest and export.
