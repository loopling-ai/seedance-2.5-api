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
