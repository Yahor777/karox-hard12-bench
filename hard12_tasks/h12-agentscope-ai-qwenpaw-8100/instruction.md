You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[Bug] Runtime blocks image input (explicitly not multimodal) while catalog/prober says supports_multimodal=true (mimo-v2.6-flash, glm-5.3-flash)

# Title: [Bug] Runtime blocks image input ("explicitly does not support multimodal") for models whose probed/catalog capability says supports_multimodal=true

## Summary

Images sent to the agent never reach the model: `view_image` logs
`view_image was called but the active model explicitly does not support multimodal input ... the model cannot see it`,
even though the same model's capability record in QwenPaw itself says
`supports_multimodal=true, supports_image=true` (probe_source: "probed", probe passed ok earlier).
The multimodal gate in the runtime appears out of sync with the provider/model capability data.

## Environment

- QwenPaw Desktop **2.2.2-beta.4** (Windows 10, AMD64)
- Backend: `qwenpaw-backend.exe` (same install), channel: Feishu + QQ
- Providers/models where observed:
  1. `mimo` / **mimo-v2.6-flash** (base_url https://api.xiaomimimo.com/v1)
  2. `workbuddy` / **glm-5.3-flash** (OpenAI-compatible local relay)
- Multi-modal prober history (from logs, 2026-09-26):
  - `Video probe done: model=mimo-v2.6-flash ok=True(color)`
  - `Image probe done: model=mimo-v2.6-pro result=True`
  - `Image probe done: model=cn:glm-5.3-flash result=True`

## Evidence from local catalog (GET /api/models, trimmed)

```json
{
  "id": "mimo",
  "extra_models": [{
    "id": "mimo-v2.6-flash",
    "supports_multimodal": true,
    "supports_image": true,
    "supports_video": true,
    "probe_source": "probed",
    "availability_status": "unverified"
  }]
}
```

A scan over all 36 providers in `/api/models` found **zero** entries with
`supports_multimodal=false` — yet the runtime rejects images for both active models.

## Reproduction

1. Configure the `mimo` provider with a valid API key, add `mimo-v2.6-flash`.
2. Ensure the prober has marked it `supports_multimodal=true` (see log excerpt above).
3. Send an image to the bot on Feishu/QQ.
4. Agent calls `view_image`.
5. Backend log:

```
WARNING | qwenpaw\agents\tools\view_media.py:643 | view_image was called but the active
model explicitly does not support multimodal input. The image at 'C:\...\.jpg' will be
shown to the user but the model cannot see it.
```

The image is displayed to the user but **never attached to the model context** — the model
answers as if no image exists. Observed repeatedly on 2026-10-03 15:14 (mimo-v2.6-flash)
and 15:31 (glm-5.3-flash), both sessions of the same agent.

## Expected behavior

When the active model's effective capability (`supports_multimodal`/`supports_image`) is
true — per catalog or prober — `view_image` should attach the image block to the model
request. If the runtime intentionally overrides catalog capability (e.g. per-request-family
limits), the decision and its reason should be logged with the exact source of the override,
so users can see *which* flag made it "not supported".

## Suspected cause

The runtime's "active model supports multimodal" check reads a different capability source
(static model template / provider default / session snapshot) than the one the prober writes
to (`/api/models` entry). Possibly a stale session-scoped snapshot: the Feishu session was
built with `model=mimo/mimo-v2.6-flash` and a later `/model switch` in that session did not
re-evaluate capabilities either. A restart of the backend is being tested by the reporter;
if that fixes it, the capability snapshot is likely cached per session/process and not
invalidated after probing or model switching.

## Workaround verified locally

None for real vision (image never enters context). OCR-based fallback (Windows.Media.Ocr)
works for text-only screenshots but loses layout/graphics. Also note the separate 2 MB
image-size limit rejected a 12.3 MB photo earlier (`exceeds the 2097152-byte image limit`)
— worth documenting/auto-compressing instead of hard-failing.

