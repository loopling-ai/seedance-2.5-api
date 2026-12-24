# Seedance 2.5 prompts

Thirty seconds is long enough for a small story. Write it in the order it happens, with the camera and the sound:

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "One continuous take, 30 seconds. A baker opens the shutters of a small shop before dawn and light spills onto the wet street. The camera follows her inside past the ovens, waits while she slides the first loaves out, then turns with her to the window as the first customer walks in. She says, \"You are early.\" Sound: shutters, the oven door, crackling crust, rain outside. No music.",
    "aspect_ratio": "16:9",
    "resolution": "720p",
    "duration": 30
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
        "prompt": "One continuous take, 30 seconds. A baker opens the shutters of a small shop before dawn and light spills onto the wet street. The camera follows her inside past the ovens, waits while she slides the first loaves out, then turns with her to the window as the first customer walks in. She says, \"You are early.\" Sound: shutters, the oven door, crackling crust, rain outside. No music.",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 30,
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
    prompt: 'One continuous take, 30 seconds. A baker opens the shutters of a small shop before dawn and light spills onto the wet street. The camera follows her inside past the ovens, waits while she slides the first loaves out, then turns with her to the window as the first customer walks in. She says, "You are early." Sound: shutters, the oven door, crackling crust, rain outside. No music.',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 30,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## Fit the events to the seconds

A place to start, not a limit of the model:

| Seconds | Room for |
| --- | --- |
| 4–6 | One action: a turn, a pour, a door opening |
| 8–12 | An action and what it causes, or one line of speech |
| 15–30 | Three or four beats in one place, with pauses |

## Where 2.5 slipped, in our own test

We gave 2.5 three hard 10-second prompts and kept the first result of each. They are on the [2.5 and 2.6 page](https://loopling.ai/arena/seedance-2.5-vs-seedance-2.6), good and bad.

| Asked for | What came | What to try |
| --- | --- | --- |
| A sugar swan shatters at one tap | It faded into pieces a beat after the tap | Give the break its own shot, close, with nothing after it |
| The camera circles a motorbike and returns to the rider | It lost the subject for about two seconds | `the rider always in frame`, or two shots |
| The camera goes through a painting in one take, with the same boat beyond | It dissolved between two shots, and the boat changed | Two clips joined on a frame, with the boat as a [reference](references.md) |

The last column is advice, not a result: try it as a [draft](drafts.md).

## Edits and extends read differently

**Edit: name the change, and nothing else.**

```json
{
  "model": "seedance-2.5",
  "task": "edit",
  "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
  "prompt": "The sky is stormy, with rain on the sea",
  "resolution": "720p"
}
```

**Extend: say what happens next, not what already happened.**

```json
{
  "model": "seedance-2.5",
  "task": "extend",
  "video_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4",
  "prompt": "The balloon sinks slowly behind the cliff until only its top shows",
  "resolution": "720p",
  "duration": 6
}
```

The parts of a prompt, words for the camera, and one prompt on several models: [Prompts that work](https://github.com/loopling-ai/seedance-api/blob/main/docs/prompts.md).
