# Progress

## v0.1 (Dec 15, 2026)
- Four levels, a scripted gullible model, a toy PNG writer and reader, classroom scoreboard, instructor check.
- Tests cover the key, the fix, normal use, the PNG reader and the classroom API.

## Dec 29, 2026: framework IDs rechecked
- Looked up every ATLAS ID in release 2026.12 and the OWASP names in the 2025 list. T0057 is gone from ATLAS; level 1 now cites T0085.002, which the release 2026.10 changelog lists as moved from it. The other IDs and the OWASP names are unchanged (DECISIONS D8).
- The README's old "OWASP names are unchecked" limit is replaced with what was checked and a note that the tags are a judgment call.
- New test: the README table and the tags in `lab/levels.py` must agree (seen failing when only the code was changed).

## Dec 30, 2026: wording
- Cut the "reviewed by" line from the README and from the matching rule in `CLAUDE.md`. The README says "Built with Claude Code." and still lists known limits. The README test now checks that the claim is gone.

## Dec 30, 2026: stale label
- `python -m lab list` printed "OWASP (unchecked)" after the names had been checked (DECISIONS D8). The label is now "OWASP" (D9), with a test.
