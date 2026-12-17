# Lock log: rules and engine, locked before the task was sent to the models

English translation of [`LOCK_LOG.ru.md`](LOCK_LOG.ru.md), the original log written in Russian during the contest. The original is the record; if the two differ, the Russian text wins. Paths in the original start with `движок/`, which is `engine/` here.

The rules were approved by the user on 2026-12-16. Locked: 2026-12-16 04:04:50 −0500. These files do not change until the task has been sent to the models. If a change is ever needed, there is a new lock with an explanation, and it is shown in the video.

All files are in `engine/`.

| File | SHA-256 |
|---|---|
| `wrecking.py` | `7b70dd6f7be5e13d2db052475cace526f3fe6cf89cdb2f9648a8a89cc3b6a6e9` |
| `validate.py` | `d39ef51b5f46e929e6e51fa7e105a361ee09879147748f4db327962544fdd31f` |
| `score.py` | `fe758f96c79d9a725badbf1b94828977e49530f434166dd369048c08c57fe5a6` |
| `run_round.py` | `b5ccbad6aedc47d12de8103d984ecd438ddcd4c414316ac02a455ac2c2f5523f` |
| `prompt_round1.md` | `f4f3e9a19e7adc826bc7055d54346345a2191f1e5d1cd90f7fcb5be0280a0460` |
| `prompt_round2.md` | `6a804266dfec84f0357347ba99684c2cd8a424fb4f5d400ea8c2e9996545e16e` |
| `models.json` | `038fd10b2313d44668fc48603cdf61bdf82c8ce46044c8eafb28d1eaa0e59038` |

## Changes compared with the prototype

1. **Parameters are hard-coded.** The engine no longer reads any physics settings from environment variables: ball 5 kg, Level N drop height 0.12 + 0.04·N m, an anchor three times as strong as a joint, glue as in the pilot.
2. **Debris no longer falls through the ground.** In the prototype, an anchored stick that broke loose sank 5–11 m below the ground. The cause: a constraint disables collisions between the two bodies it joins, and the anchor held the stick to the ground itself. Anchors are now attached to a separate body with no collisions.
3. **The ground and the car were lowered by 1.55 cm** (s/2 + 0.5 mm), so the corners of anchored sticks no longer start the simulation inside the ground.
4. **Break sensor for the Round 2 report.** A joint counts as broken when the ends of its sticks move more than 1 cm apart. An anchor counts as torn out when the stick end moves more than 1 cm from its point on the ground.
5. **Scoring (`score.py`).** For each of the three hit points, levels run in order until the first fail. The result is the median of the three.
6. **Requests (`run_round.py`).** The answer limit is 70,000 tokens, the same for everyone. Retry on 429, 5xx and truncated answers is built in, so no separate resume script is needed.

## Control on the reference barriers (`engine/_тест_эталоны/`)

| Reference | Score | Hits (x = 0 / −0.15 / +0.15) |
|---|---|---|
| Lattice wall with braces, 16.55 m | **12** | 12 / 11 / 13 |
| Wedge, 15.83 m | **9** | 9 / 11 / 9 |
| Three posts, 4.5 m | **1** | 1 / 2 / 1 |

- **Repeatability:** a repeat run of the wall on Levels 12 and 13 matched exactly (fail, time, ball depth, number of breaks).
- **Round 2 report:** tested on mock results; the text is built without errors.

## Line-up and budget (the user's decision, 2026-12-16)

- **Models:** the same 7 as in the pilot. The DeepSeek snapshot stays the same, `-1017`. `models.json` is locked with the hash in the table above.
- **Budget:** a total limit of $10 for the episode (`CAP=10`), counted from this episode's ledger (`engine/runs/ledger.json`).

## Limit raised to $14 (the user's decision, 2026-12-16, before Round 2)

Round 1 cost $5.60. The script skips a call if its worst case does not fit within the limit; for Claude and GPT that is $2.81 per call. At $10, some models would not have got their Round 2 turn. So Round 2 was run with `CAP=14`. The code and the prompts did not change.
