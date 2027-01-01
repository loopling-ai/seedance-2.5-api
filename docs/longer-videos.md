# Longer than 30 seconds with Seedance 2.5

One generation runs up to 30 seconds. For a minute, open each shot on the last frame of the one before and join them:

```python
"""A minute in three shots: each opens on the last frame of the one before, then ffmpeg joins them.

Needs LOOPLING_API_KEY, the requests package and ffmpeg.
"""
import os
import subprocess
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

SHOTS = [
    (20, "A paper boat sets off down a rain-filled street gutter at night, neon in the water, the camera low beside it"),
    (20, "The paper boat passes under a parked bicycle and speeds up as the gutter steepens, the camera low beside it"),
    (20, "The paper boat slides into a wide still puddle, slows, and turns under a red sign, the camera low beside it"),
]


def render(body: dict) -> dict:
    res = requests.post(API, headers=HEADERS, json=body)
    if res.status_code != 202:
        raise SystemExit(res.text)
    while True:
        poll = requests.get(f"{API}/{res.json()['id']}", headers=HEADERS)
        if poll.status_code >= 429:  # on a 429 or a 5xx, read again
            time.sleep(5)
            continue
        poll.raise_for_status()
        gen = poll.json()
        if gen["status"] == "succeeded":
            return gen["video"]
        if gen["status"] in ("failed", "cancelled"):
            raise SystemExit((gen.get("error") or {}).get("message", gen["status"]))
        time.sleep(5)


frame = None
for n, (seconds, prompt) in enumerate(SHOTS):
    body = {"model": "seedance-2.5", "prompt": prompt, "resolution": "720p", "duration": seconds, "return_last_frame": True}
    body |= {"first_frame_url": frame} if frame else {"aspect_ratio": "16:9"}
    video = render(body)
    frame = video["last_frame_url"]
    with open(f"shot{n}.mp4", "wb") as f:
        f.write(requests.get(video["url"]).content)
    print(f"shot{n}.mp4")

with open("shots.txt", "w") as f:
    f.writelines(f"file 'shot{n}.mp4'\n" for n in range(len(SHOTS)))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "shots.txt",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "minute.mp4"], check=True)
print("Saved minute.mp4")
```

At 720p this minute costs three 20-second clips: <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=20 clips=3 -->$10.47<!-- prices:end -->.

## How it works

`"return_last_frame": true` adds `video.last_frame_url`, a PNG at the clip's size, at no charge. It is a link like any other, so the next request can open on it:

```json
{
  "model": "seedance-2.5",
  "prompt": "A paper boat sets off down a rain-filled street gutter at night",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration": 20,
  "return_last_frame": true
}
```

## Last frame, or extend?

| | Last frame → first frame | [Extend](extend-and-edit.md) |
| --- | --- | --- |
| What the model sees | One still | The source's last 2 seconds, in motion |
| Good for | A pause, a change of pace | Movement that must carry on |
| 10 more seconds at 1080p | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=10 -->$4.15<!-- prices:end --> | <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=17 rate=with_video -->$4.46<!-- prices:end --> |

## Make the joins hold

- End a shot on a quiet frame, with a still subject and a slow camera. The next shot has only that one still to go on.
- Say the constant things in every prompt: the place, the light, where the camera is. The model reads one prompt at a time.
- Sound starts afresh in each clip. For one track under the whole film, render with `"generate_audio": false` and lay it in afterwards.
- For the same face over many shots, use [reference images](references.md) and cut between shots instead of joining them.

A whole film from your script or a brief, 15 seconds and up, planned and cut for you: [ai-film-generator-api](https://github.com/loopling-ai/ai-film-generator-api).
