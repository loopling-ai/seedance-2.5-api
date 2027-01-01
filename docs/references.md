# Seedance 2.5 reference to video

Up to 50 references in one request: 30 images, 10 videos and 10 sounds. Seedance 2.5 Flash takes 20, the 2.0 models 12.

```python
"""Images, a video and a sound in one Seedance 2.5 request. Needs LOOPLING_API_KEY and the requests package."""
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
        "prompt": "The hot-air balloon in image 1 passes behind the girl with the red kite in image 2, moving the way the balloon in video 1 moves. The burner and the gulls of audio 1.",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "reference_video_urls": [
            "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        ],
        "reference_audio_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/burner-and-gulls.mp3",
        ],
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 6,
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
with open("kite.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved kite.mp4")
```

## Submit only

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "The balloon in image 1 rises behind the girl with the red kite in image 2",
    "reference_image_urls": [
      "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
      "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp"
    ],
    "aspect_ratio": "16:9",
    "resolution": "1080p",
    "duration": 8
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
        "prompt": "The balloon in image 1 rises behind the girl with the red kite in image 2",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "aspect_ratio": "16:9",
        "resolution": "1080p",
        "duration": 8,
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
    prompt: 'The balloon in image 1 rises behind the girl with the red kite in image 2',
    reference_image_urls: [
      'https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp',
      'https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp',
    ],
    aspect_ratio: '16:9',
    resolution: '1080p',
    duration: 8,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## A sound alone

Seedance 2.5 takes a recording with only a prompt beside it. The 2.0 models need an image or a video too.

```json
{
  "model": "seedance-2.5",
  "prompt": "Dawn over the hills, a balloon's burner fires and gulls circle, with the sound of audio 1",
  "reference_audio_urls": [
    "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/burner-and-gulls.mp3"
  ],
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration": 5
}
```

## Let the references set the shape

At 480p and 720p, `adaptive` follows the references. At 1080p, at 4K and in a draft it needs a first frame, so name a ratio.

```json
{
  "model": "seedance-2.5",
  "prompt": "The balloon in image 1 drifts over the valley",
  "reference_image_urls": [
    "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp"
  ],
  "aspect_ratio": "adaptive",
  "resolution": "720p",
  "duration": 5
}
```

## Limits

| | On `seedance-2.5` |
| --- | --- |
| In all | 50 |
| Images | 30, up to 30 MB each |
| Videos | 10, MP4 or MOV, up to 50 MB each, 30 seconds in all |
| Sounds | 10, MP3 or WAV, up to 15 MB each, 2 to 30 seconds in all |
| Beside a first or last frame | No: `conflicting_references` |

## What they cost

Images and sounds: nothing extra. A video bills its seconds beside the clip's, at the with-video rate, and counts as at least two thirds of the clip.

| At 1080p | Seconds billed | Price |
| --- | --- | ---: |
| 8 s from images | 8 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=8 -->$3.32<!-- prices:end --> |
| 8 s with a 4 s video | 8 + 6 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=14 rate=with_video -->$3.67<!-- prices:end --> |
| 8 s with a 10 s video | 8 + 10 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=18 rate=with_video -->$4.72<!-- prices:end --> |

Trim a motion reference to the seconds that show the motion.

How to name references in the prompt, and how to keep one character over many clips: [Reference to video, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/reference-to-video.md).
