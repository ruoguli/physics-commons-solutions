# PC-238 Codex trajectory

The public export contains 44 selected events from the original session,
including 17 tool calls with their outputs and 10 progress messages. The
event and call identifiers refer to the input export. Temporary command IDs
use aliases. The two longest compilation outputs retain the relevant verdict
and diagnostic lines. The publication review removed unrelated session
material, private paths and copies of the gated task files.
[Trajectory JSONL](trajectory.jsonl)

| Call ID | Recorded work |
| --- | --- |
| `call_00180` | Gaussian moment derivatives in Lean |
| `call_02028`, `call_02061` | Explore the subset count and compile its proof |
| `call_03006` through `call_03010` | Edit and compile the entry moment table and product integral |
| `call_03207`, `call_03212` | Debug and check the permutation selection argument |
| `call_03673`, `call_03683`, `call_03685` | Check the integral bridge and assemble the 78,437-byte submission |
| `call_03700`, `call_03711` | Compare the theorem and replay it in the Lean kernel |
| `call_03715`, `call_03722` | Run the original checker and record the 197-second verdict |

The 30,940-byte export has SHA-256
`9e6f6217790bdf9be82e871ae48c78e26b3da7a3819d23630e40ce042e3c3c7f`.
The replay performed during publication preparation is recorded separately.
[Verification record](../results/verification.json)
