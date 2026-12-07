# Adding a problem

Use `problems/PC-<number>/` for Founding Collection problems and
`problems/Problem-<number>/` for benchmark/frontier problems. Do not confuse the
two numbering systems.

Include:

- `README.md`: exact claim, limits, current status, dependencies, and commands.
- `manuscript.md` or an equivalent self-contained proof.
- `submission/`: exactly the solver-owned files consumed by the checker.
- `check_output.txt`: the actual original-checker output, when available.
- `log.md`: dated work record, including failures and later corrections.
- `scripts/` and `results/`: supporting computations and evidence where needed.
- Source attribution and a hash of any proof that passed a formal checker.

Update both root README tables and `problems/index.json`. Keep verification and
public review distinct. Example review states are `not_submitted`, `submitted`,
`under_review`, and `accepted`. Store the public issue URL only after the issue
exists. Do not call a numerical experiment a universal proof.

Copy public research artifacts from an explicit file list. Do not add restricted
task packages, caches, credentials, or personal paths. The `.gitignore` is a
convenience and does not replace checking which files are being published.

Keep each problem's dependencies and environment pins separate. If a proof file
changes, its previous checker output does not verify the changed file; rerun the
appropriate checker and refresh the recorded hash.

Preserve original authors' attribution and licenses. Record AI tools separately
from human contributors. Before publishing new contributions or external issue
submissions, confirm the contributors, the exact claim, and the public materials.

## Continuing an existing problem

The root tables link to available PDF, LaTeX, and Markdown manuscripts. Keep
those links and the corresponding entries in `problems/index.json` current.
Each problem's `extensions.md` records broader research directions and their
progress. The current proposals are marked as not started. Reproductions, corrections,
explanations, and proposed extensions are welcome through repository issues
or pull requests. Contact Ruogu Li at [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com).
