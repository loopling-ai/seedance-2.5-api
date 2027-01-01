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
