# Seedance 2.5 image to video

Send the picture as `first_frame_url`, and a second one as `last_frame_url` to end on it. Seedance 2.5 does this at every size, 1080p and 4K included:

```python
"""Seedance 2.5 between two pictures, at 1080p. Needs LOOPLING_API_KEY and the requests package."""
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
        "prompt": "The balloon drifts out from the misty hills until the land falls away and it hangs over the sea beside the cliff",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-hot-air-balloon.webp",
        "last_frame_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.webp",
        "resolution": "1080p",
        "duration": 8,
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
with open("balloon.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved balloon.mp4")
```

From one picture alone: [`image_to_video.py`](../examples/image_to_video.py).

## Submit only

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "The paper boat drifts across the puddle as rain begins to fall",
    "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
    "resolution": "1080p",
    "duration": 6
  }'
```

**Python**

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
    json={
        "model": "seedance-2.5",
        "prompt": "The paper boat drifts across the puddle as rain begins to fall",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
        "resolution": "1080p",
        "duration": 6,
    },
)
if res.status_code != 202:
    raise SystemExit(res.text)  # the error says which field to fix
print(res.json()["id"])
```

**Node**

```javascript
const res = await fetch('https://loopling.ai/v1/video/generations', {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${process.env.LOOPLING_API_KEY}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    model: 'seedance-2.5',
    prompt: 'The paper boat drifts across the puddle as rain begins to fall',
    first_frame_url: 'https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp',
    resolution: '1080p',
    duration: 6,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## A picture in 4K

```json
{
  "model": "seedance-2.5",
  "prompt": "Rain rings spread on the water, the boat barely moves, static camera",
  "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
  "resolution": "4k",
  "duration": 5
}
```

## Try the movement as a draft first

A draft takes frames too. Promote the one that moves the way you want: [Drafts](drafts.md).

```json
{
  "model": "seedance-2.5",
  "draft": true,
  "prompt": "The boat spins once and drifts out of frame to the right",
  "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
  "duration": 5
}
```

## The shape

- Leave `aspect_ratio` out: the clip has the picture's shape.
- Send a fixed ratio: both frames are center-cropped to it, at every resolution.

## Frames or references

| You want | Send |
| --- | --- |
| The clip to start on exactly this picture | `first_frame_url` |
| This person or product, in a new scene | `reference_image_urls`: [References](references.md) |
| Both in one clip | Not in one request. Make a still of the scene first, then animate it |

What a picture must be, and why a link is refused: [Image to video, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/image-to-video.md#what-the-picture-must-be). A picture on your disk: [Your own files](https://github.com/loopling-ai/seedance-api/blob/main/docs/upload-files.md).
