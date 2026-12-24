# Seedance 2.5 errors, and the fix

Each request here is refused on purpose, before anything is charged.

| Message | `code` | Fix |
| --- | --- | --- |
| `duration must be an integer between 4 and 30 seconds for seedance-2.5` | `invalid_duration` | A number from 4 to 30, not a string |
| `prompt is required unless a first frame, an image or a video reference is given; audio references alone need a prompt` | `missing_prompt` | Add a prompt |
| `first_frame_url / last_frame_url cannot be combined with reference_* inputs on Seedance; choose frames or references` | `conflicting_references` | Keep one kind |
| `last_frame_url requires first_frame_url` | `missing_first_frame` | Add the first frame |
| `reference_image_urls accepts at most 30 entries for this model` | `too_many` | 30 images, 10 videos, 10 sounds |
| `seedance-2.5 at 1080p takes aspect_ratio adaptive only with first_frame_url; set a fixed ratio` | `unsupported_aspect_ratio` | Send `16:9` or another fixed ratio |
| `a draft renders at 480p only; promote it to 1080p or 4k afterwards` | `unsupported_resolution` | Leave `resolution` out of the draft |
| `a draft promotes to 1080p or 4k` | `unsupported_resolution` | Send one of those with `draft_id` |
| `task extend needs video_url: the clip to extend` | `missing_video_url` | Add the source clip |
| `task edit needs a prompt: what to change` | `missing_prompt` | Say what changes |
| `task edit takes no first or last frame: the source clip sets the shot` | `conflicting_references` | Drop the frames |
| `clips are delivered without a watermark; leave watermark out or send false` | `unsupported_parameter` | Leave it out |

## Catch it in your code

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
    json={"model": "seedance-2.5", "prompt": "A paper boat in the rain", "duration": 45},
)
if res.status_code != 202:
    error = res.json()["error"]
    print(error["param"], error["code"], error["message"], sep=" | ")
```

What to retry, and how: [Errors and retries](https://github.com/loopling-ai/seedance-api/blob/main/docs/errors-and-retries.md).
