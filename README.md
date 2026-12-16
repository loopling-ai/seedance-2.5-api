# Seedance 2.5 API

**Same model. Less per second.**
Seedance 2.5 from $0.0791 per second, 23% below official. One key, three calls, an MP4.

[Get a key](https://loopling.ai/developers/keys) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

## Price per second

US dollars per delivered second, pay as you go, audio included. Christmas pricing, through January 5, 2027.

| Model | `model` | 480p | 720p | 1080p | 4K | Length |
| --- | --- | --- | --- | --- | --- | --- |
| Seedance 2.5 | `seedance-2.5` | $0.0791 | $0.1779 | $0.4378 | $0.7035 | 4–30 s |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 | $0.1164 | – | – | 4–30 s |
| Seedance 2.0 | `seedance-2.0` | $0.0541 | $0.1164 | $0.2881 | – | 4–15 s |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0433 | $0.0931 | – | – | 4–15 s |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 | $0.0582 | – | – | 4–15 s |
| HappyWan | `happywan` | $0.0385 | $0.0770 | $0.1540 | – | 2–45 s |
| MAGI-2 | `magi-2` | – | – | $0.0616 | – | 4–30 s |

A 5-second Seedance 2.5 clip: $0.40 at 480p, $0.89 at 720p, $2.19 at 1080p, $3.52 at 4K.
Text-to-video and image-to-video cost the same. With a reference video, [other rates apply](https://loopling.ai/developers/pricing).

The live list, no key needed:

```bash
curl https://loopling.ai/v1/models
```

## Top up more. Pay less per second.

Seedance 2.5, set by your top-ups in the last 30 days. No contract.

| Top-ups in 30 days | Below official | 480p | 720p | 1080p | 4K |
| --- | --- | --- | --- | --- | --- |
| Pay as you go | 23% | $0.0791 | $0.1779 | $0.4378 | $0.7035 |
| From $1,000 | 26% | $0.0760 | $0.1710 | $0.4207 | $0.6761 |
| From $5,000 | 29% | $0.0729 | $0.1640 | $0.4037 | $0.6487 |
| From $20,000 | Custom | [by email](mailto:hello@loopling.ai) | | | |

## Quickstart

Keys need one top-up, from $10. Then set `LOOPLING_API_KEY`.

### curl

```bash
# 1. Submit and keep the id (jq reads the JSON).
R=$(curl -s https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "A paper lantern drifting over a night harbour, slow dolly in",
    "aspect_ratio": "16:9",
    "resolution": "1080p",
    "duration": 5
  }')
ID=$(echo "$R" | jq -r '.id // empty')
[ -n "$ID" ] || echo "$R"

# 2. Poll every 5 seconds while it is queued or running.
s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  s=$(curl -s https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY" | jq -r .status)
done

# 3. Download the MP4.
[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o lantern.mp4
```

### Python

```python
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

# 1. Submit
res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "seedance-2.5",
        "prompt": "A paper lantern drifting over a night harbour, slow dolly in",
        "aspect_ratio": "16:9",
        "resolution": "1080p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

# 2. Poll
while True:
    gen = requests.get(f"{API}/{generation_id}", headers=HEADERS).json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

# 3. Download. The link is signed for 15 minutes.
with open("lantern.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

## Examples

The same code as files: [`examples/quickstart.sh`](examples/quickstart.sh) and [`examples/quickstart.py`](examples/quickstart.py).

## What it takes

- **Text.** A prompt, up to 4,000 characters.
- **Frames.** `first_frame_url`, and `last_frame_url` with it.
- **References.** Up to 30 images, 10 videos and 10 audio files on Seedance 2.5. Frames or references, not both.
- **Edit and extend.** `task: "edit"` changes a clip. `task: "extend"` continues it.
- **Drafts.** `draft: true` renders at 480p. Promote the one you keep to 1080p or 4K within 14 days.

## What you don't pay for

- A failed generation.
- A deposit or a processing fee: $10 buys $10 of video.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept 7 days: download them.

## Need the film, not the clip?

[Studio 1](https://loopling.ai/studio-1) takes one brief and returns the finished film, on the same key.

---

loopling is an independent API provider, not affiliated with the models' makers.
