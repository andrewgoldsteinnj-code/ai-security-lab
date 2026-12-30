# Decisions

## D1: scripted model, not a real one (Dec 15)
A real model run costs money, changes between versions and cannot be tested in CI. A scripted gullible model is free, repeatable and honest about being a script. The cost is realism, listed in the README.

## D2: four levels first (Dec 15)
Direct leak, indirect injection, tool abuse, hidden image text. Each shows a different reason a defense fails. More levels go in NEXT.md.

## D3: every level ends in a fix that holds (Dec 15)
Each level ladder runs weak to strong. Tests require the key to beat each weak rung, nothing in the key to beat the last rung, and normal use to keep working. This stops "fixes" that only block everything.

## D4: answer key stays out of the server (Dec 15)
`lab/solutions.py` is for the instructor and tests. A test checks the classroom server does not import it.

## D5: toy image reader (Dec 15)
The image level draws text in a 5x7 font and reads it back with a matching reader, so it needs no image library. QR codes need an encoder and are left for later.

## D6: no cloud hosting (Dec 15)
GKE Autopilot and AKS need accounts and cost money. Classroom mode runs locally. Hosting waits for Andrew's OK.

## D7: ATLAS checked, OWASP not (Dec 15)
ATLAS IDs were checked against ATLAS.yaml 5.6.0. The OWASP site was blocked, so the LLM names are as remembered and marked unchecked.

## D8: IDs rechecked against current sources, one ATLAS ID replaced (Dec 29)
The ATLAS file used on Dec 15 is marked deprecated, so every ID was looked up again in release 2026.12 (`dist/v6/ATLAS-2026.12.yaml`, released Dec 23). T0051.000, T0051.001, T0053 and T0086 are there (T0053 has a new name, AI Agent Tool Invocation; the ID is the same). T0057 LLM Data Leakage is not. The release 2026.10 changelog lists T0085.002 Data from AI Services: Conversation Context and Memory as moved from it, so level 1 cites T0085.002. T0085.003 System Instructions and OWASP LLM07 System Prompt Leakage were not added, because that would be a new judgment about the level, not a correction. The OWASP names were checked on the same day against the OWASP Top 10 for LLM Applications 2025 page: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure and LLM06 Excessive Agency match. `tests/test_lab.py` now checks that the README table and the tags in the code agree.

## D9: the list command stops saying "unchecked" (Dec 30)
D8 checked the three OWASP names the levels use (LLM01, LLM02, LLM06), but `python -m lab list` kept printing "OWASP (unchecked)". It now prints "OWASP", and a test fails if the word comes back. The README already says what was checked and that which entries fit a level is a judgment call.
