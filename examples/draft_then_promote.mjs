// A 480p draft, then the same shot at 1080p. Needs LOOPLING_API_KEY and Node 18 or later.
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const headers = { Authorization: `Bearer ${process.env.LOOPLING_API_KEY}` }

async function render(body, file) {
  const res = await fetch(API, {
    method: 'POST',
    headers: { ...headers, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  const { id, error } = await res.json()
  if (res.status !== 202) throw new Error(error.message)
  for (;;) {
    const poll = await fetch(`${API}/${id}`, { headers })
    if (poll.status >= 429) { // on a 429 or a 5xx, read again
      await new Promise((r) => setTimeout(r, 5000))
      continue
    }
    const gen = await poll.json()
    if (!poll.ok) throw new Error(gen.error.message)
    if (gen.status === 'succeeded') {
      const clip = await fetch(gen.video.url)
      await fs.promises.writeFile(file, Buffer.from(await clip.arrayBuffer()))
      return id
    }
    if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
    await new Promise((r) => setTimeout(r, 5000))
  }
}

const draftId = await render({
  model: 'seedance-2.5',
  draft: true,
  prompt: 'A paper lantern drifts over a night harbour, slow dolly in, boats creaking below',
  aspect_ratio: '16:9',
  duration: 5,
}, 'draft.mp4')
console.log('Watch draft.mp4. Its id is', draftId)

// Run this part once you like the draft: up to 14 days later.
await render({ model: 'seedance-2.5', draft_id: draftId, resolution: '1080p' }, 'final.mp4')
console.log('Saved final.mp4')
