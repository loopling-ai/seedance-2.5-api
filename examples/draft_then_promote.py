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
