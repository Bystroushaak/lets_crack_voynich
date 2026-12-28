# Theory register

[`teorie.toml`](teorie.toml) holds theories about the cipher, the wheel and the reading of the manuscript as data: who claims what, whether it was tested properly, with what verdict and where it was measured. It is a research register, not a work plan; the plan is in [TODO](../archiv/TODO_2026-11-06.md), the task families in the [family register](../distributed/rodiny/README.md).

A `[[teorie]]` row = one theory. Fields:

| field | what it holds |
|---|---|
| `id` | short unique key |
| `text` | what the theory claims, in one sentence, in the wheel alphabet |
| `kdo` | `RemoteFox` (his idea), `agent` (the agent's idea), `oba` (the idea is his, the shape or fixed choices were added by the agent or the code; what the agent added is a search axis, not a fixed choice) |
| `stav` | `nezkouseno`; `zkouseno_blbe` (it ran, but with a flaw: reading before the canon of 19 Oct, the s2 score blind to a partial cipher, the cracker before the fix of 15 Oct, a check failed or the score does not measure on the manuscript; such a verdict excludes nothing); `zkouseno` (the verdict stands on a passed check and a reading by the canon); `bezi` |
| `verdikt` | in words and with numbers, empty until there is one |
| `fakta` | codes of [FAKTA](../FACTS.md) rows, separated by commas |
| `osa` | axes of the machine grammar the theory touches: A state input, B output, C plaintext unit, D when the wheel turns, E number of independent settings, F transcription after output, G frame and core, H key, I reading of the wheel, J scribe (foreign pieces, errors), K language, L direction of traversal and start |
| `remotefox` | optional: what RemoteFox said about the theory, with the date |
| `agent` | optional: what the agent added, what the code forced or what the controller prescribed; a search axis, not a fixed choice |
| `poznamka` | where the theory comes from (with the date), what holds it back, whether it reads directly or narrows the brute-force space |

Order in the file: open ones at the top (what reads directly or narrows the space first), then the tested ones, parameters of reading last. After every result write-up the row is updated.
