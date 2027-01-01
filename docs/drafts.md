# Seedance 2.5 drafts

Render a shot at 480p, look at it, and pay for 1080p or 4K only when it is right. Only `seedance-2.5` has this.

```python
"""Three 480p drafts of a shot, then the one you like at 1080p. Needs LOOPLING_API_KEY and the requests package.

    python draft_then_promote.py                 # renders the drafts and prints their ids
    python draft_then_promote.py vgen_... 1080p  # promotes one: 1080p or 4k
"""
import os
import sys
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}


def submit(body: dict) -> str:
    res = requests.post(API, headers=HEADERS, json=body)
    if res.status_code != 202:
        raise SystemExit(res.text)
    return res.json()["id"]


def save(generation_id: str) -> None:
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
            print(generation_id, (gen.get("error") or {}).get("message", gen["status"]))
            return
        time.sleep(5)
    with open(f"{generation_id}.mp4", "wb") as f:
        f.write(requests.get(gen["video"]["url"]).content)
    print(f"{generation_id}.mp4", f"promote it until {gen['draft_expires_at']}" if "draft_expires_at" in gen else "")


if len(sys.argv) == 3:
    save(submit({"model": "seedance-2.5", "draft_id": sys.argv[1], "resolution": sys.argv[2]}))
else:
    drafts = [submit({
        "model": "seedance-2.5",
        "draft": True,
        "prompt": "A paper lantern drifts over a night harbour, slow dolly in, boats creaking below",
        "aspect_ratio": "16:9",
        "duration": 5,
        "seed": seed,
    }) for seed in (1, 2, 3)]
    for draft in drafts:
        save(draft)
```

Draft and final in one run, in Node: [`draft_then_promote.mjs`](../examples/draft_then_promote.mjs).

## 1. Draft

Add `"draft": true` and leave `resolution` out.

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "draft": true,
    "prompt": "A paper lantern drifts over a night harbour, slow dolly in",
    "aspect_ratio": "16:9",
    "duration": 5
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
        "draft": True,
        "prompt": "A paper lantern drifts over a night harbour, slow dolly in",
        "aspect_ratio": "16:9",
        "duration": 5,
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
    draft: true,
    prompt: 'A paper lantern drifts over a night harbour, slow dolly in',
    aspect_ratio: '16:9',
    duration: 5,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

It renders and bills as a 480p clip. When it is done, `draft_expires_at` says until when you can promote it: 14 days from its creation.

## 2. Promote

Send the draft's id and a resolution, `1080p` or `4k`. Nothing else about the shot.

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "draft_id": "vgen_01J9X7D2R4T6",
    "resolution": "1080p"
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
        "draft_id": "vgen_01J9X7D2R4T6",
        "resolution": "1080p",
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
    draft_id: 'vgen_01J9X7D2R4T6',
    resolution: '1080p',
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

This is a new generation, with its own id. Poll it like any other.

## What carries over

| From the draft | Yours to send again |
| --- | --- |
| `prompt`, frames, references, `duration`, `aspect_ratio`, `generate_audio`, `seed` | `resolution`, `output_format`, `return_last_frame`, `webhook_url`, `metadata`, `user` |

Sending one from the left column answers `draft_parameter_reused`, even with the same value. To change the prompt, make another draft.

## What it saves

| A 5-second shot, five tries | Price |
| --- | ---: |
| Five clips at 1080p | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=5 clips=5 -->$10.40<!-- prices:end --> |
| Five drafts | <!-- prices:start cost model=seedance-2.5 resolution=480p seconds=5 clips=5 -->$1.95<!-- prices:end --> |
| Then one promotion to 1080p | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=5 -->$2.08<!-- prices:end --> |
| Or one promotion to 4K | <!-- prices:start cost model=seedance-2.5 resolution=4k seconds=5 -->$3.52<!-- prices:end --> |

A draft you do not promote costs only itself. If you would keep the first take anyway, render it at 1080p straight away: a draft then only adds to the bill.

## Three takes to choose from

Send the same draft with three seeds:

```json
{
  "model": "seedance-2.5",
  "draft": true,
  "prompt": "A paper lantern drifts over a night harbour, slow dolly in",
  "aspect_ratio": "16:9",
  "duration": 5,
  "seed": 2
}
```

## When it is refused

| `code` | Why |
| --- | --- |
| `unsupported_resolution` | A draft at anything but 480p, or a promotion to anything but 1080p or 4K |
| `unsupported_aspect_ratio` | A draft with `adaptive` and no first frame. Name a ratio |
| `unsupported_parameter` | `draft` on another model |
| `draft_not_found` | Not the id of a draft of this account |
| `draft_not_ready` | The draft is still rendering |
| `draft_expired` | More than 14 days old. The draft's own clip is still yours |
| `draft_not_promotable` | This draft cannot be promoted. `message` says why |
| `draft_parameter_reused` | You sent a field the draft already set |
