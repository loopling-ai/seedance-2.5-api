# Seedance 2.5 sound and dialogue

Sound is on unless you turn it off, and costs nothing extra. Put speech in quotes, then list the sounds.

**curl**

```bash
curl https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedance-2.5",
    "prompt": "Night market in the rain, one continuous take. A vendor lifts the lid off a steamer, looks up and says, \"Last two. You are lucky.\" Steam rolls past the lens. Sound: rain on a tarpaulin, the lid, a distant scooter. No music.",
    "aspect_ratio": "9:16",
    "resolution": "720p",
    "duration": 8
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
        "prompt": "Night market in the rain, one continuous take. A vendor lifts the lid off a steamer, looks up and says, \"Last two. You are lucky.\" Steam rolls past the lens. Sound: rain on a tarpaulin, the lid, a distant scooter. No music.",
        "aspect_ratio": "9:16",
        "resolution": "720p",
        "duration": 8,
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
    prompt: 'Night market in the rain, one continuous take. A vendor lifts the lid off a steamer, looks up and says, "Last two. You are lucky." Steam rolls past the lens. Sound: rain on a tarpaulin, the lid, a distant scooter. No music.',
    aspect_ratio: '9:16',
    resolution: '720p',
    duration: 8,
  }),
})
const generation = await res.json()
if (res.status !== 202) throw new Error(generation.error.message)
console.log(generation.id)
```

## Two people speaking

Name who speaks before each line, and give each line its moment. Thirty seconds leaves room for pauses.

```json
{
  "model": "seedance-2.5",
  "prompt": "Two old friends on a harbour bench at dusk, static camera. The man in the cap says, \"You kept the boat.\" The woman laughs, looks at the water, and says, \"The boat kept me.\" They sit in silence. Sound: ropes creaking, small waves, a bell far off. No music.",
  "aspect_ratio": "16:9",
  "resolution": "1080p",
  "duration": 15
}
```

## Match a recording

One request holds up to 10 sounds, 2 to 30 seconds in all. On 2.5 they need no picture beside them:

```json
{
  "model": "seedance-2.5",
  "prompt": "A balloon crew at dawn, the burner firing as in audio 1, gulls overhead",
  "reference_audio_urls": [
    "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/burner-and-gulls.mp3"
  ],
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration": 5
}
```

## Hear it in a draft

A [draft](drafts.md) has sound. The promotion keeps the draft's `generate_audio`, so decide on sound before you draft.

A silent clip, your own voice track, and taking the sound out of a clip: [Sound and dialogue, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/sound-and-dialogue.md).
