"""Image to video on Seedance 2.5. Needs LOOPLING_API_KEY and the requests package.

The clip opens on the image at first_frame_url, a public http(s) image.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "seedance-2.5",
        "prompt": "The lantern lifts off the water and drifts toward the masts",
        "first_frame_url": "https://example.com/lantern.jpg",
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("lantern-from-image.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
