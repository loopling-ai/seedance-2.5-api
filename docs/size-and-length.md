# Seedance 2.5 resolution, aspect ratio and length

480p, 720p, 1080p and 4K, 4 to 30 seconds, six ratios, every combination of them. Vertical 4K:

```python
"""A vertical 4K clip on Seedance 2.5. Needs LOOPLING_API_KEY and the requests package."""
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
        "prompt": "Vertical. A dancer in a red dress turns once under a single street lamp, snow falling through the light, slow push in. Snow underfoot, a far-off train.",
        "aspect_ratio": "9:16",
        "resolution": "4k",
        "duration": 5,
    },
)
if res.status_code != 202:
    raise SystemExit(res.text)  # the error says which field to fix
generation_id = res.json()["id"]
print("Submitted", generation_id)

# 2. Poll every 5 seconds
while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    if poll.status_code >= 429:  # on a 429 or a 5xx, read again
        time.sleep(5)
        continue
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise SystemExit(f"{gen['status']}: {(gen.get('error') or {}).get('message', '')}")
    time.sleep(5)

# 3. Download
with open("dancer.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved dancer.mp4")
```

## Which resolution

| `resolution` | Per second | Use it for |
| --- | ---: | --- |
| `480p` | <!-- prices:start rate model=seedance-2.5 resolution=480p -->$0.0775<!-- prices:end --> | Choosing a shot. Or a [draft](drafts.md), which can be promoted |
| `720p` | <!-- prices:start rate model=seedance-2.5 resolution=720p -->$0.1745<!-- prices:end --> | Feeds and previews |
| `1080p` | <!-- prices:start rate model=seedance-2.5 resolution=1080p -->$0.4150<!-- prices:end --> | Delivery |
| `4k` | <!-- prices:start rate model=seedance-2.5 resolution=4k -->$0.7035<!-- prices:end --> | Large screens, and room to crop |

```json
{
  "model": "seedance-2.5",
  "prompt": "A slow pan over a table set for dinner, candles lit",
  "aspect_ratio": "21:9",
  "resolution": "1080p",
  "duration": 12
}
```

When 4K, 1080p or drafts cannot be taken for the moment, the submit answers `503 provider_unavailable` and charges nothing. You never get a smaller clip than you asked for. See what is open now:

```bash
curl -s https://loopling.ai/v1/models/seedance-2.5 | jq .availability
```

## `adaptive`

| | 480p, 720p | 1080p, 4K, a draft |
| --- | --- | --- |
| With a first frame | The frame's shape | The frame's shape |
| With references | The references' shape | Refused: name a ratio |
| From text | Taken, but name a ratio to choose the shape | Refused: name a ratio |

With a first frame, leaving `aspect_ratio` out means the same as `adaptive`.

## Length

Whole seconds, 4 to 30. Outside that:

```json
{
  "error": {
    "type": "invalid_request_error",
    "code": "invalid_duration",
    "message": "duration must be an integer between 4 and 30 seconds for seedance-2.5",
    "param": "duration"
  }
}
```

For more than 30 seconds: [Longer than 30 seconds](longer-videos.md).
