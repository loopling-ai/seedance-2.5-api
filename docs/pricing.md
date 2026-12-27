# What Seedance 2.5 costs

<!-- prices:start line model=seedance-2.5 -->$0.0775 a second at 480p, $0.1745 at 720p, $0.4150 at 1080p and $0.7035 at 4K<!-- prices:end -->, pay as you go, sound included.

## A clip

<!-- prices:start ladder model=seedance-2.5 seconds=4,5,8,10,15,20,30 -->
| Clip | 480p | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: |
| 4 s | $0.31 | $0.70 | $1.66 | $2.82 |
| 5 s | $0.39 | $0.88 | $2.08 | $3.52 |
| 8 s | $0.62 | $1.40 | $3.32 | $5.63 |
| 10 s | $0.78 | $1.75 | $4.15 | $7.04 |
| 15 s | $1.17 | $2.62 | $6.23 | $10.56 |
| 20 s | $1.55 | $3.49 | $8.30 | $14.07 |
| 30 s | $2.33 | $5.24 | $12.45 | $21.11 |

Seedance 2.5, pay as you go, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

Text, frames, reference images and sounds all cost this. A failed clip costs nothing.

## With more volume

<!-- prices:start volume model=seedance-2.5 -->
| Paid top-ups in the last 30 days | Below list | 480p | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pay as you go | 23% to 27% | $0.0775 | $0.1745 | $0.4150 | $0.7035 |
| From $1,000 | 26% to 27% | $0.0760 | $0.1710 | $0.4150 | $0.6761 |
| From $5,000 | 29% | $0.0729 | $0.1640 | $0.4037 | $0.6487 |

Seedance 2.5, US dollars per second. Rates by what the account paid in top-ups in the 30 days before each request, applied from the next request and stepping back when the sum falls under a line. From $20,000 a month: custom pricing, quoted in writing by email. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

## With a reference video, an extend or an edit

A video you send is billed too, at its own rate: <!-- prices:start line model=seedance-2.5 rate=with_video -->$0.0473 a second at 480p, $0.1064 at 720p, $0.2619 at 1080p and $0.4340 at 4K<!-- prices:end -->.

<!-- prices:start tiers models=seedance-2.5 rate=with_video -->
| Model | Resolution | Pay as you go | From $1,000 | From $5,000 |
| --- | --- | ---: | ---: | ---: |
| Seedance 2.5 | 480p | $0.0473 | $0.0455 | $0.0436 |
| Seedance 2.5 | 720p | $0.1064 | $0.1022 | $0.0981 |
| Seedance 2.5 | 1080p | $0.2619 | $0.2517 | $0.2415 |
| Seedance 2.5 | 4K | $0.4340 | $0.4171 | $0.4002 |

US dollars per billed second with a reference video, by what the account paid in top-ups in the last 30 days. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

| At 720p | Seconds billed | Price |
| --- | --- | ---: |
| 5 s with a 10 s reference video | 5 + 10 | <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=15 rate=with_video -->$1.60<!-- prices:end --> |
| 10 s with a 3 s reference video | 10 + 7 | <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=17 rate=with_video -->$1.81<!-- prices:end --> |
| Extend by 5 s | 5 + 4 | <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=9 rate=with_video -->$0.96<!-- prices:end --> |
| Edit a 6 s clip | 6 + 6 | <!-- prices:start cost model=seedance-2.5 resolution=720p seconds=12 rate=with_video -->$1.28<!-- prices:end --> |

## A draft, then the final

A draft costs a 480p clip and its promotion a clip at the new size. For 5 seconds at 1080p: <!-- prices:start cost model=seedance-2.5 resolution=480p seconds=5 -->$0.39<!-- prices:end --> and <!-- prices:start cost model=seedance-2.5 resolution=1080p seconds=5 -->$2.08<!-- prices:end -->. [When that pays](drafts.md#what-it-saves).

## What a budget buys

<!-- prices:start money models=seedance-2.5,seedance-2.5-flash usd=100 -->
| Model | 480p | 720p | 1080p | 4K |
| --- | ---: | ---: | ---: | ---: |
| Seedance 2.5 | 1,290 s | 573 s | 240 s | 142 s |
| Seedance 2.5 Flash | 1,934 s | 859 s | – | – |

Whole seconds of video $100 buys, pay as you go. From [`/v1/models`](https://loopling.ai/v1/models), read on December 27, 2026.
<!-- prices:end -->

## Read the price in code

```python
import math

import requests

model = requests.get("https://loopling.ai/v1/models/seedance-2.5").json()
for resolution, rate in model["pricing"]["usd_payg_per_second"].items():
    clip = math.ceil(round(rate * 30 * 100, 6)) / 100  # rounded up to the cent, once a clip
    print(resolution, f"${rate} a second", f"${clip:.2f} for 30 seconds")
```

No key needed. When a clip is charged, and how the rounding goes: [Pricing, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/pricing.md#when-you-are-charged).
