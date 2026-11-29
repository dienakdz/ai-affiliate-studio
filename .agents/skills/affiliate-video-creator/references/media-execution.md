# Media execution and handoff

## Choose a supported route

1. Inspect the active agent's native image and video tools. Confirm input support, generation type, costs or included quota, and a saved local output. A skill or subscription name does not establish API or model access.
2. If needed, check officially supported integrations for the existing account. Use the approved product interface when direct access is absent and its terms, browser capability, and asset permissions allow it. Never use private endpoints, credentials taken from browser storage, or limit workarounds.
3. For Flow, check the account UI and choose a supported first-frame portrait model. Use one result per shot with a duration at least the planned trim plus usable seconds. Recheck the displayed credit cost. Prefer one diagnostic shot for a difficult product before spending on the rest. Save original downloads unmodified and record provider, model, prompt revision, take, duration and visible marking. The current UI and official guides establish what can run. [Flow generation](https://support.google.com/flow/answer/16353334?hl=en) · [Model support](https://support.google.com/flow/answer/16352836?hl=en) · [Included credits](https://support.google.com/flow/answer/16526234)
4. Antigravity can use its available tools or the same authorized subscription interface. Keep the job files local and check available capabilities when switching. See the [workstation snapshot](../../../../docs/PROTOTYPE_CAPABILITIES.md).

## When media is blocked

Finish evidence, script, still review, narration, caption timing and delivery copy as far as the available inputs allow. Prepare one job-level handoff with the supported interface and any required interaction, exact accepted input file per shot, the matching prompt, ratio, duration, one-result setting, expected destination, and model information to return. Run `studio.py handoff` to collect missing shots. Keep `state.json` authoritative and update the handoff after a prompt or asset changes.

When takes arrive, check actual files even if the state still says blocked. Resolve the matching source and inspect before acceptance. Retry only when the failure or available integration has changed, or the review identifies a targeted repair. Use FFmpeg, OpenCV and still previews for post-production and planning. Record an animatic or a pan/zoom treatment by its actual type, and keep the required AI motion stage pending until genuine generated footage exists.
