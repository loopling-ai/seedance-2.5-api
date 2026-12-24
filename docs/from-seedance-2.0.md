# From Seedance 2.0 to 2.5

Change `model` to `seedance-2.5`. The request keeps its shape, with [two things to check](#what-to-check).

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "At dawn on a misty lake, an old fisherman hauls a net into his wooden boat; the camera pushes in slowly from the bow. Lapping water and creaking oars.",
    "aspect_ratio": "16:9",
    "resolution": "720p",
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
        "prompt": "At dawn on a misty lake, an old fisherman hauls a net into his wooden boat; the camera pushes in slowly from the bow. Lapping water and creaking oars.",
        "aspect_ratio": "16:9",
        "resolution": "720p",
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
    prompt: 'At dawn on a misty lake, an old fisherman hauls a net into his wooden boat; the camera pushes in slowly from the bow. Lapping water and creaking oars.',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 10,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## What you gain

| | `seedance-2.0` | `seedance-2.5` |
| --- | --- | --- |
| Longest clip | 15 s | 30 s |
| References | 12: 9 images, 3 videos, 3 sounds | 50: 30 images, 10 videos, 10 sounds |
| Reference video, in all | 15 s | 30 s |
| Sound as the only reference | No | Yes |
| [Drafts](drafts.md) | No | Yes |
| Resolutions | 480p to 4K | 480p to 4K |

## What it costs

<!-- prices:start table models=seedance-2.0,seedance-2.5,seedance-2.5-flash -->
| Model | `model` | 480p | 720p | 1080p | 4K | Length |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Seedance 2.0 | `seedance-2.0` | $0.0541 | $0.1164 | $0.2881 | $0.5987 | 4–15 s |
| Seedance 2.5 | `seedance-2.5` | $0.0791 | $0.1779 | $0.4378 | $0.7035 | 4–30 s |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 | $0.1164 | – | – | 4–30 s |

US dollars per second of video, pay as you go, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 24, 2026.
<!-- prices:end -->

Seedance 2.5 Flash takes the same request at 480p and 720p, up to 30 seconds, with up to 20 references:

```json
{
  "model": "seedance-2.5-flash",
  "prompt": "At dawn on a misty lake, an old fisherman hauls a net into his wooden boat",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration": 20
}
```

## What to check

- `adaptive` with reference images and no first frame works on 2.0 at 1080p, and is refused on 2.5 there. Name a ratio.
- The same `seed` does not carry over: a new model is a new take. Run your most used prompts through both before you switch.

Coming from another API: [Move from the official API or from fal](https://github.com/loopling-ai/seedance-api/blob/main/docs/migrate.md).
