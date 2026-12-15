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
