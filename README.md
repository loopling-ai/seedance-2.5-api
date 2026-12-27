# Seedance 2.5 API

Seedance 2.5 costs <!-- prices:start line model=seedance-2.5 -->$0.0775 a second at 480p, $0.1745 at 720p, $0.4150 at 1080p and $0.7035 at 4K<!-- prices:end -->, pay as you go, audio included. <!-- prices:start below model=seedance-2.5 -->23% to 27%<!-- prices:end --> below official pay as you go, <!-- prices:start below model=seedance-2.5 tier=volume_20k -->29%<!-- prices:end --> from $5,000 of top-ups in 30 days.

**Same model. Less per second.**
Seedance 2.5 by REST API: text, frames or references in, an MP4 with sound out. One key, three calls.

[Get a key](https://loopling.ai/developers/keys) · [Model page](https://loopling.ai/developers/models/seedance-2.5) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

Seedance 2.6 is on the same key, at <!-- prices:start line model=seedance-2.6 -->$0.1690 a second at 720p, $0.4790 at 1080p and $0.7783 at 4K<!-- prices:end -->, and so is 2.6 Flash: [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api). Seedance 2.0, 2.0 Fast and 2.0 Mini: [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api).

## Made with Seedance 2.5

<a href="https://loopling.ai/developers/models/seedance-2.5"><img src="assets/seedance-2.5-felt-friends.webp" width="640" alt="A felt rabbit in a miniature meadow of paper flowers at morning. Made with Seedance 2.5. Footage: the model's maker"></a>

**Felt friends in a morning meadow.** Made with Seedance 2.5, from text alone. The footage is the model maker's own: it plays in the Playground on the [Seedance 2.5 page](https://loopling.ai/developers/models/seedance-2.5), which opens on this prompt, as published with the clip. The still is the maker's and is not covered by this repository's MIT license.

> Generate a 10-second warm and healing stop-motion-style video of small animals. The scene is a handmade miniature grassland set, with soft morning sunlight falling on a small meadow full of wildflowers. The little rabbit and squirrel in the frame have an adorable handmade felt / wool-felt toy texture, fluffy yet with clearly visible handcrafted fibers, and their movements show a subtle frame-by-frame stop-motion feel.

## Seedance 2.5 API price per second

<!-- prices:start table models=all -->
| Model | `model` | 480p | 720p | 1080p | 2K | 4K | Length |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| PixVerse V7 | `pixverse-v7` | $0.0270 | $0.0540 | $0.1080 | $0.2025 | – | 4–60 s |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | – | $0.0535 | $0.0802 | – | $0.1605 | 3–15 s |
| Seedance 2.6 | `seedance-2.6` | – | $0.1690 | $0.4790 | – | $0.7783 | 4–30 s |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 | $0.0781 | $0.1571 | – | – | 4–30 s |
| Muse Video 2 | `muse-video-2` | – | $0.0616 | – | – | – | 4–30 s |
| Kling 4.5 | `kling-4.5` | $0.0295 | – | $0.1398 | – | – | 3–45 s |
| Kling 4.0 | `kling-4.0` | – | $0.0905 | $0.1355 | – | – | 4–30 s |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 | $0.0582 | – | – | – | 4–15 s |
| HappyWan | `happywan` | $0.0385 | $0.0770 | $0.1540 | – | – | 2–45 s |
| MAGI-2 | `magi-2` | – | – | $0.0616 | – | – | 4–30 s |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 | $0.1164 | – | – | – | 4–30 s |
| Seedance 2.5 | `seedance-2.5` | $0.0775 | $0.1745 | $0.4150 | – | $0.7035 | 4–30 s |
| Seedance 2.0 | `seedance-2.0` | $0.0541 | $0.1164 | $0.2881 | – | $0.5987 | 4–15 s |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0375 | $0.0810 | – | – | – | 4–15 s |

US dollars per second of video, pay as you go, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

A 5-second Seedance 2.5 clip: <!-- prices:start clip5 model=seedance-2.5 -->$0.39 at 480p, $0.88 at 720p, $2.08 at 1080p and $3.52 at 4K<!-- prices:end -->.
Text-to-video and image-to-video cost the same. With a reference video, [other rates apply](https://loopling.ai/developers/docs/models#sec-billing).

<!-- prices:start volume model=seedance-2.5 -->
| Paid top-ups in the last 30 days | Below list | 480p | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pay as you go | 23% to 27% | $0.0775 | $0.1745 | $0.4150 | $0.7035 |
| From $1,000 | 26% to 27% | $0.0760 | $0.1710 | $0.4150 | $0.6761 |
| From $5,000 | 29% | $0.0729 | $0.1640 | $0.4037 | $0.6487 |

Seedance 2.5, US dollars per second. Rates by what the account paid in top-ups in the 30 days before each request, applied from the next request and stepping back when the sum falls under a line. From $20,000 a month: custom pricing, quoted in writing by email. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

What a video costs at each length, and how the official token price turns into a price per second: [Seedance 2.5 API pricing](https://loopling.ai/developers/guides/seedance-2.5-api-pricing).

The live list, no key needed:

```bash
curl https://loopling.ai/v1/models
```

## At a glance

| | Seedance 2.5 |
| --- | --- |
| `model` | `seedance-2.5`. Also here: `seedance-2.5-flash`, `seedance-2.0`, `seedance-2.0-fast`, `seedance-2.0-mini` |
| Length | 4–30 s, whole seconds (5 when you leave it out) |
| Resolution | `480p`, `720p`, `1080p` or `4k` (`720p` when you leave it out) |
| Aspect ratio | `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, `adaptive` |
| Starts from | Text, a first frame, a first and a last frame, or references |
| References | Up to 50: 30 images, 10 videos, 10 audio. Frames or references, not both |
| Edit and extend | `task: "edit"` changes a clip, `task: "extend"` continues it. Both need a prompt, up to <!-- prices:start chars model=seedance-2.5 with=task -->14,600<!-- prices:end --> characters |
| Drafts | `draft: true` renders at 480p. Promote the one you keep to 1080p or 4K within 14 days |
| Prompt | Up to <!-- prices:start chars model=seedance-2.5 -->15,000<!-- prices:end --> characters. Optional with a first frame or an image or video reference |
| Sound | On, unless you send `generate_audio: false` |

## What it does not take

- No frames and references in one request (`conflicting_references`).
- No `adaptive` ratio at 1080p or 4K without a first frame; on Seedance 2.5 Flash, at no resolution without one.
- No audio references alone on Seedance 2.0, 2.0 Fast and 2.0 Mini: send an image or a video beside them (`reference_limit`).
- No watermark: `"watermark": true` is refused.

Every model's limits: [Models & pricing](https://loopling.ai/developers/docs/models).

## Quickstart

### Seedance 2.5 in Claude Code, Codex and Cursor

Add our MCP server, sign in with your browser, and ask for a clip in the chat, from words or from your own picture. You need no API key, only one top-up, from $10.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp  # Claude Code
codex mcp add loopling --url https://loopling.ai/mcp  # Codex
```

Cursor, Gemini CLI, Claude's chat, and how to set what each may spend: [video generation MCP server](https://github.com/loopling-ai/video-generation-mcp).

### Seedance 2.5 from your own code

You need a loopling account with one completed top-up, then a key from [API keys](https://loopling.ai/developers/keys). Set it as `LOOPLING_API_KEY`.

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
    "resolution": "720p",
    "duration": 5
  }')
ID=$(echo "$R" | jq -r '.id // empty')
[ -n "$ID" ] || echo "$R"

# 2. Poll every 5 seconds while it is queued or running.
s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  s=$(curl -s https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY" | jq -r '.status // .error.message')
done

# 3. Download the MP4, or say how it ended.
[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o lantern.mp4
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: $s"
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
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

# 2. Poll
while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

# 3. Download. The link is valid for 7 days.
with open("lantern.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

### Node

Node 18 or later. No package to install.

```javascript
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const key = process.env.LOOPLING_API_KEY
if (!key) throw new Error('Set LOOPLING_API_KEY first.')
const headers = { Authorization: `Bearer ${key}` }

// 1. Submit
const res = await fetch(API, {
  method: 'POST',
  headers: { ...headers, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'seedance-2.5',
    prompt: 'A paper lantern drifting over a night harbour, slow dolly in',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 5,
  }),
})
const generation = await res.json()
if (!res.ok) throw new Error(generation.error?.message ?? `HTTP ${res.status}`)

// 2. Poll
let gen
for (;;) {
  const poll = await fetch(`${API}/${generation.id}`, { headers })
  gen = await poll.json()
  if (!poll.ok) throw new Error(gen.error?.message ?? `HTTP ${poll.status}`)
  if (gen.status === 'succeeded') break
  if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
  await new Promise((r) => setTimeout(r, 5000))
}

// 3. Download. The link is valid for 7 days.
const file = await fetch(gen.video.url)
await fs.promises.writeFile('lantern.mp4', Buffer.from(await file.arrayBuffer()))
```

### Image to video in Python

Send a public image URL as `first_frame_url`. The clip opens on it. Add `last_frame_url` to close on another.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
    json={
        "model": "seedance-2.5",
        "prompt": "The paper boat drifts across the puddle as rain begins to fall and the neon reflections ripple",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/seedance-2.5-api/main/assets/seedance-2.5-flash-paper-boat.webp",
        "resolution": "480p",
        "duration": 5,
    },
)
res.raise_for_status()
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 5 seconds at 480p: <!-- prices:start cost model=seedance-2.5 resolution=480p seconds=5 -->$0.39<!-- prices:end -->. The frame is a still we host; put your own link in its place.

Leave `aspect_ratio` out and the first frame sets the shape. A fixed ratio center-crops the frame to it.

## Guides

[Text to video](docs/text-to-video.md) · [Image to video](docs/image-to-video.md) · [References](docs/references.md) · [Extend and edit](docs/extend-and-edit.md) · [Drafts](docs/drafts.md) · [Sound](docs/sound.md) · [Resolution and length](docs/size-and-length.md) · [Longer than 30 seconds](docs/longer-videos.md) · [Prompts](docs/prompts.md) · [Pricing](docs/pricing.md) · [From Seedance 2.0](docs/from-seedance-2.0.md) · [Errors](docs/errors.md)

For every Seedance model: [polling and webhooks](https://github.com/loopling-ai/seedance-api/blob/main/docs/polling-and-webhooks.md), [errors and retries](https://github.com/loopling-ai/seedance-api/blob/main/docs/errors-and-retries.md), [rate limits](https://github.com/loopling-ai/seedance-api/blob/main/docs/rate-limits.md) and [moving from another API](https://github.com/loopling-ai/seedance-api/blob/main/docs/migrate.md), in [seedance-api](https://github.com/loopling-ai/seedance-api).

## Examples

The same code as files: [`quickstart.sh`](examples/quickstart.sh), [`quickstart.py`](examples/quickstart.py), [`quickstart.mjs`](examples/quickstart.mjs) and [`image_to_video.py`](examples/image_to_video.py).

## Questions

### What is Seedance 2.5?

Seedance 2.5 is ByteDance's video model. It turns text, a first frame, a first and a last frame, or up to 50 references into a clip of 4–30 seconds at up to 4K, with sound on or off. On the loopling API, its model id is `seedance-2.5`.

### What does the Seedance 2.5 API cost per second?

Pay as you go, Seedance 2.5 costs <!-- prices:start line model=seedance-2.5 -->$0.0775 a second at 480p, $0.1745 at 720p, $0.4150 at 1080p and $0.7035 at 4K<!-- prices:end -->. Each clip is billed per delivered second, rounded up to the cent once, with audio included.

### What is the lowest Seedance 2.5 API price on loopling?

It is <!-- prices:start below model=seedance-2.5 tier=volume_20k -->29%<!-- prices:end --> below official, from $5,000 of top-ups in the last 30 days. From $1,000 it is <!-- prices:start below model=seedance-2.5 tier=volume_5k -->26% to 27%<!-- prices:end -->, and pay as you go <!-- prices:start below model=seedance-2.5 -->23% to 27%<!-- prices:end -->. Every size at every rate: [the price table](#seedance-25-api-price-per-second).

### What does a 5-second or 10-second Seedance 2.5 video cost?

A 5-second clip costs <!-- prices:start clip model=seedance-2.5 seconds=5 -->$0.39 at 480p, $0.88 at 720p, $2.08 at 1080p and $3.52 at 4K<!-- prices:end -->. A 10-second clip costs <!-- prices:start clip model=seedance-2.5 seconds=10 -->$0.78 at 480p, $1.75 at 720p, $4.15 at 1080p and $7.04 at 4K<!-- prices:end -->. Pay as you go, audio included. To save on takes, render a 480p draft (`"draft": true`) and promote the one you keep to 1080p or 4K within 14 days: [Drafts](docs/drafts.md).

### What does $10 buy?

About <!-- prices:start buys model=seedance-2.5 usd=10 -->129 seconds at 480p, 57 at 720p, 24 at 1080p or 14 at 4K<!-- prices:end -->. $10 is the smallest top-up.

### How do I get a Seedance 2.5 API key?

Sign in at [loopling.ai](https://loopling.ai/developers/keys) with Google or an emailed link, make one top-up, and create a key. No waitlist and no contract. Then send `"model": "seedance-2.5"` to `POST /v1/video/generations`. Step by step: [Seedance 2.5 API access](https://loopling.ai/developers/guides/seedance-2.5-api-access).

### Seedance 2.5 Flash or Seedance 2.5?

Flash renders 480p and 720p, takes up to 20 references, and costs <!-- prices:start line model=seedance-2.5-flash -->$0.0517 a second at 480p and $0.1164 at 720p<!-- prices:end -->. Seedance 2.5 adds 1080p and 4K and up to 50 references; both run 4–30 s.

### Seedance 2.5 or Seedance 2.6?

Both are on the same key, and the request is the same. Seedance 2.5 renders 480p to 4K and has a draft mode. Seedance 2.6 renders 720p, 1080p and 4K, at <!-- prices:start line model=seedance-2.6 -->$0.1690 a second at 720p, $0.4790 at 1080p and $0.7783 at 4K<!-- prices:end -->: [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api).

### Can Seedance 2.5 extend or edit a video?

Yes: send the clip as `video_url` with `"task": "extend"` or `"task": "edit"` and a prompt. [Extend and edit](docs/extend-and-edit.md).

### Can I call Seedance 2.5 from Python or ComfyUI?

Yes. From Python, send `POST /v1/video/generations` with `"model": "seedance-2.5"` and poll the id it returns: the [Python quickstart](#python) above is the whole script, and the [Python guide](https://loopling.ai/developers/docs/python) has more. In ComfyUI, the loopling Video nodes ([comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video)) list `seedance-2.5` in their model dropdown and run on the same API key.

### How do I turn an image into a video in Python?

POST the image's public URL as `first_frame_url`, with `model` and `prompt`, then poll the generation as in the quickstart. It costs the same as text-to-video: [Image to video in Python](#image-to-video-in-python). Every model on this key that takes a picture, and its price a second: [Image to video API](https://loopling.ai/developers/guides/image-to-video-api).

### Can I use code written for the official Seedance 2.5 API?

Yes. Change the address and the key. The model's name and the rest of the request stay.

```bash
curl https://loopling.ai/api/v3/contents/generations/tasks \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2-5-260628",
    "content": [
      {"type": "text", "text": "A paper lantern drifting over a night harbour, slow dolly in"}
    ],
    "resolution": "720p",
    "ratio": "16:9",
    "duration": 8
  }'
```

Read the task at the same path with its `id` at the end, until `status` is `succeeded`. The clip is at `content.video_url`. As pasted: 8 seconds at 720p, <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=8 -->$1.40<!-- prices:end -->. What it reads and what it refuses: [Seedance format](https://loopling.ai/developers/docs/seedance-format).

### Can I use my OpenAI, OpenRouter, Replicate or fal code with Seedance 2.5?

Yes. With the OpenAI SDK, change three lines: the address, the key and the model.

```python
import os

from openai import OpenAI

client = OpenAI(base_url="https://loopling.ai/v1", api_key=os.environ["LOOPLING_API_KEY"])
video = client.videos.create_and_poll(
    model="seedance-2.5",
    prompt="A paper lantern drifting over a night harbour, slow dolly in",
    seconds="8",
    size="1280x720",
)
client.videos.download_content(video.id).write_to_file("lantern.mp4")
```

As pasted: 8 seconds at 720p, <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=8 -->$1.40<!-- prices:end -->. Code for [OpenRouter](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/openrouter-video-generation-alternative.md), [Replicate](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/replicate-alternative-for-video-generation.md) or [fal](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/fal-ai-alternative-for-video-generation.md) changes two, the address and the key, and the model keeps its name.

## What you don't pay for

- A failed generation. It reads `failed` with `ink_charged: 0`.
- A deposit or a processing fee.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept until you delete them.

## Same key, other models

<!-- prices:start siblings self=seedance-* -->
| Model | `model` | From, per second | Length | Code |
| --- | --- | ---: | --- | --- |
| PixVerse V7 | `pixverse-v7` | $0.0270 at 480p | 4–60 s | [pixverse-v7-api](https://github.com/loopling-ai/pixverse-v7-api) |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | $0.0535 at 720p | 3–15 s | [Model page](https://loopling.ai/developers/models/omni-1.2-flash) |
| Muse Video 2 | `muse-video-2` | $0.0616 at 720p | 4–30 s | [muse-video-2-api](https://github.com/loopling-ai/muse-video-2-api) |
| Kling 4.5 | `kling-4.5` | $0.0295 at 480p | 3–45 s | [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api) |
| Kling 4.0 | `kling-4.0` | $0.0905 at 720p | 4–30 s | [kling-4.0-api](https://github.com/loopling-ai/kling-4.0-api) |
| HappyWan | `happywan` | $0.0385 at 480p | 2–45 s | [happywan-api](https://github.com/loopling-ai/happywan-api) |
| MAGI-2 | `magi-2` | $0.0616 at 1080p | 4–30 s | [magi-2-api](https://github.com/loopling-ai/magi-2-api) |

All of them as ComfyUI nodes: [comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video). The finished film from your script or a brief, on the same key: [loopling 1.1](https://github.com/loopling-ai/ai-film-generator-api). From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

Images on the same key: Google's Nano Banana 3, from a prompt or up to 14 images of yours, at 1K or 2K: [nano-banana-3-api](https://github.com/loopling-ai/nano-banana-3-api).

---

loopling is an independent API provider, not affiliated with the models' makers.
