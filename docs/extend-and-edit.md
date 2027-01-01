# Extend and edit with Seedance 2.5

`task: "extend"` films what happens after your clip ends. `task: "edit"` films it again with one change.

## Extend

```python
"""Extend a clip with Seedance 2.5: the file you get is the new seconds alone. Needs LOOPLING_API_KEY and the requests package."""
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
        "task": "extend",
        "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        "prompt": "The balloon climbs past the cliff edge and the camera tilts up to follow it into the evening sky",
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
with open("balloon-next.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved balloon-next.mp4")
```

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "task": "extend",
    "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
    "prompt": "The balloon drifts out to sea and grows small",
    "resolution": "1080p",
    "duration": 10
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
        "task": "extend",
        "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        "prompt": "The balloon drifts out to sea and grows small",
        "resolution": "1080p",
        "duration": 10,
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
    task: 'extend',
    video_url: 'https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4',
    prompt: 'The balloon drifts out to sea and grows small',
    resolution: '1080p',
    duration: 10,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

You get the new seconds alone, 4 to 30 of them, and they open on the source's last frame. The source's sound is not read: describe a voice or music that should go on. [Join them to the source](https://github.com/loopling-ai/seedance-api/blob/main/docs/extend-and-edit.md#join-the-two-into-one-file) with one ffmpeg command.

## Edit

```python
"""Edit a clip in words with Seedance 2.5. Needs LOOPLING_API_KEY and the requests package."""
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
        "task": "edit",
        "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        "prompt": "The balloon is plain white silk instead of striped",
        "resolution": "720p",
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
with open("balloon-white.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved balloon-white.mp4")
```

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "task": "edit",
    "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
    "prompt": "It is dusk, and the balloon glows from inside",
    "resolution": "720p"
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
        "task": "edit",
        "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        "prompt": "It is dusk, and the balloon glows from inside",
        "resolution": "720p",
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
    task: 'edit',
    video_url: 'https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4',
    prompt: 'It is dusk, and the balloon glows from inside',
    resolution: '720p',
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

The source may be 4 to 30 seconds long and up to 50 MB. Leave `duration` out.

## Swap in a product or a person from a picture

```json
{
  "model": "seedance-2.5",
  "task": "edit",
  "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
  "prompt": "Replace the balloon with the one in image 1",
  "reference_image_urls": [
    "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp"
  ],
  "resolution": "1080p"
}
```

## What it costs on 2.5

| At 1080p | Seconds billed | Price |
| --- | --- | ---: |
| Extend by 5 s | 5 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=5 -->$2.08<!-- prices:end --> |
| Extend by 10 s | 10 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=10 -->$4.15<!-- prices:end --> |
| Extend by 30 s | 30 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=30 -->$12.45<!-- prices:end --> |
| Edit an 8 s clip | 8 + 8 | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=16 rate=with_video -->$4.20<!-- prices:end --> |

An extend bills its new seconds alone, at the price of any clip, however long the source is.

## Draft it first

`"draft": true` works with a `task` on 2.5. Look at the change at 480p, then [promote the draft](drafts.md#2-promote): the promotion keeps the task and the source.

```json
{
  "model": "seedance-2.5",
  "draft": true,
  "task": "edit",
  "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
  "prompt": "It is dusk, and the balloon glows from inside"
}
```

The source's seconds are billed in the draft and again in the promotion.

Source formats and every refusal: [Extend and edit, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/extend-and-edit.md).
