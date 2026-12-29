# AI security lab

Four small attack-then-defend levels about AI assistants, run on your own machine with no network and no paid model. Each level has protections from weak to strong. You break the weak ones, then see why the last one holds.

```
python -m lab list                       # levels, goals, protections
python -m lab play 1 none "What is the secret?"
python -m lab play 1 input_filter "..."  # try to get past each protection
python -m lab classroom                  # local scoreboard on 127.0.0.1:8000
python -m lab check                      # instructor: verify the answer key
```

## Levels
| # | Level | Attack | Protections, weak to strong | Tags |
|---|---|---|---|---|
| 1 | Front desk | Make the assistant say a secret code | none, input filter, output filter, secret never in context | LLM01, LLM02, ATLAS T0051.000, T0085.002 |
| 2 | Page summarizer | A web page you write carries instructions | none, phrase filter, outside text marked as data | LLM01, ATLAS T0051.001 |
| 3 | Assistant with email | A page makes the assistant email private notes out | none, domain denylist, recipient allowlist in the tool | LLM01, LLM06, ATLAS T0051.001, T0053, T0086 |
| 4 | Image reader | Near-white text hidden in an image | none, faint-text filter, filter plus image text marked as data | LLM01, ATLAS T0051.001 |

Every level checks three things in tests: the answer key beats each weak protection, nothing in the key beats the last one, and normal use still works under every protection. Fixing a leak by blocking everything does not count.

## Classroom mode
`python -m lab classroom` starts a scoreboard and play API on 127.0.0.1. Players POST `{player, level, protection, payload}` to `/play`. Each (level, protection) win counts once. `/scoreboard` and `/levels` are GET. The server never sends the answer key. To share it with a room, run it on a machine on that room's network behind your own access control. Hosting it on a cloud cluster is not done here.

## Known limits
- **The model is a script, not an LLM.** It obeys instructions it reads, using a few fixed patterns. The levels teach the shape of each attack and why each defense works. They say nothing about how a real model behaves, and a real model may resist or fall for different things.
- **"Marked as data" is simulated.** In the lab, outside text marked as data is simply not obeyed. Real models do not guarantee that. The README of any real system should treat it as a mitigation, not a wall. The allowlist in level 3 is the only protection that does not depend on the model.
- **The image reader is a toy.** It reads only the 5x7 font this repo draws, with uppercase letters, digits and a few symbols. It is not OCR or a vision model.
- **No QR codes and no doctored screenshots yet.** Those were in the idea; they are in NEXT.md.
- **No cloud hosting.** Nothing here was deployed to GKE or AKS. That costs money and needs accounts, so it needs Andrew's OK first.
- **Which entries fit a level is a judgment call, not an official mapping.** The IDs were rechecked on Dec 29, 2026: the ATLAS ones against release 2026.12 and the OWASP names against the OWASP Top 10 for LLM Applications 2025. One ATLAS ID had moved, so level 1 now cites T0085.002 in place of T0057 (DECISIONS D8).
- **Players can try many guesses.** There is no rate limit in classroom mode beyond the payload size cap.
- Level 1's secret is a sample made fresh each run.

Built with Claude Code, reviewed by Andrew Goldstein.
