# Seedance 2.5 text to video

`seedance-2.5` renders 4 to 30 seconds in one take, at 480p, 720p, 1080p or 4K. Thirty seconds, start to finish:

```python
"""A 30-second single take on Seedance 2.5. Needs LOOPLING_API_KEY and the requests package."""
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
        "prompt": "One continuous take, 30 seconds. A baker opens the shutters of a small shop before dawn and light spills onto the wet street. The camera follows her inside past the ovens, waits while she slides the first loaves out, then turns with her to the window as the first customer walks in. She says, \"You are early.\" Sound: shutters, the oven door, crackling crust, rain outside. No music.",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 30,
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
with open("bakery.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved bakery.mp4")
```

At 720p those 30 seconds cost <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=30 -->$5.24<!-- prices:end -->.

## Submit only

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "A glassblower turns a glowing vase in a dark workshop, sparks drifting, slow push in. Furnace roar.",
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
        "prompt": "A glassblower turns a glowing vase in a dark workshop, sparks drifting, slow push in. Furnace roar.",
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
    prompt: 'A glassblower turns a glowing vase in a dark workshop, sparks drifting, slow push in. Furnace roar.',
    aspect_ratio: '16:9',
    resolution: '1080p',
    duration: 8,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## Shorter bodies for common jobs

Send each to the same endpoint.

**A draft at 480p, to choose the shot**

```json
{
  "model": "seedance-2.5",
  "draft": true,
  "prompt": "A glassblower turns a glowing vase in a dark workshop, sparks drifting, slow push in",
  "duration": 8
}
```

**Vertical, for a phone**

```json
{
  "model": "seedance-2.5",
  "prompt": "A street cook tosses noodles over a high flame, close, the wok filling the frame",
  "aspect_ratio": "9:16",
  "resolution": "1080p",
  "duration": 6
}
```

**A 4K still life**

```json
{
  "model": "seedance-2.5",
  "prompt": "Macro shot of a watch movement, brass gears turning, static camera, soft light from the left",
  "aspect_ratio": "1:1",
  "resolution": "4k",
  "duration": 5
}
```

**No sound**

```json
{
  "model": "seedance-2.5",
  "prompt": "Clouds pour over a mountain ridge at first light",
  "resolution": "1080p",
  "duration": 10,
  "generate_audio": false
}
```

## What 2.5 does with the fields

| Field | On `seedance-2.5` |
| --- | --- |
| `duration` | 4 to 30, a whole number. 5 when left out |
| `resolution` | `480p`, `720p`, `1080p`, `4k`. 720p when left out |
| `aspect_ratio` | `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`. 16:9 when left out |
| `prompt` | Up to <!-- prices:start chars model=seedance-2.5 -->15,000<!-- prices:end --> characters |
| `draft` | Only this model has it: [Drafts](drafts.md) |
| `seed` | The same request and seed return the same video for 7 days |

Waiting, webhooks, downloads and retries are the same on every model: [polling and webhooks](https://github.com/loopling-ai/seedance-api/blob/main/docs/polling-and-webhooks.md), [download](https://github.com/loopling-ai/seedance-api/blob/main/docs/download.md), [errors and retries](https://github.com/loopling-ai/seedance-api/blob/main/docs/errors-and-retries.md).
