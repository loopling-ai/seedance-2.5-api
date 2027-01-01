"""Images, a video and a sound in one Seedance 2.5 request. Needs LOOPLING_API_KEY and the requests package."""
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
        "prompt": "The hot-air balloon in image 1 passes behind the girl with the red kite in image 2, moving the way the balloon in video 1 moves. The burner and the gulls of audio 1.",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "reference_video_urls": [
            "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
        ],
        "reference_audio_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/burner-and-gulls.mp3",
        ],
        "aspect_ratio": "16:9",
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
with open("kite.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
print("Saved kite.mp4")
