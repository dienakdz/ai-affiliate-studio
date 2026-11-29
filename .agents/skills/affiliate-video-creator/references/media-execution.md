# Execute generated footage

Use this for `generative` jobs. The agent owns the generation, download and import of each usable clip wherever it has authorized access.

## Select a compatible route

1. Pick image-to-video when exact SKU details matter. Use an approved start frame and one observable action. Pick text-to-video for a scene without an identity-sensitive starting view. Write a full shot description including the subject, environment, camera and intended hold. Reserve fast motion or a second reference frame for a model tested on that control.
2. Inspect the current agent's native tools, connected integrations and approved local runtimes. Evaluate existing subscription interfaces when the agent can operate them through supported browser controls. Match input type, aspect ratio, usable length, export, account entitlement, quota and asset permissions. Choose based on these checks. The [execution notes](../../../../docs/VIDEO_EXECUTION.md) list candidates and actual test results.
3. Run one short diagnostic take with the most useful observable action and the minimum authorized input. Download it into the job and confirm it decodes, provides enough frames for the edit and preserves product or identity details. Keep the original file and provider markings. Record the tool, model, prompt, input revision, settings, take and approved trim. Continue with the remaining scenes after the diagnostic passes.

## ComfyUI graph preflight

Use a known model-and-workflow pair on an approved target. Confirm node packs, checkpoints, encoder, VAE, disk, GPU, precision and model license. Inventory literal model references in a trusted API-format graph.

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

## Recover from a blocked route

If a tool cannot submit, return or preserve the required clip, check other compatible authorized routes. Confirm a provider-specific upload permission before sending assets elsewhere. Use account approval or manual browser action only when the remaining step genuinely needs the user. A subscription UI entitlement and an API entitlement are separate checks. Preserve accepted takes when retrying unfinished shots.

Finish independent evidence, still review, narration, caption timing and delivery draft work. Keep the requested motion stage `blocked` if no compatible authorized route remains. Record tested routes, failure points and the next action that would unblock it. Use `studio.py handoff` only when an identified operator must generate or return missing clips. Read the new files on resume, check actual motion and product fidelity, and continue the edit.
