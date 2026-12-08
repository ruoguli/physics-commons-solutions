# PC-6300 research log

## 2026-12-06 — task acquisition

- Read the full Physics Commons join.txt and saved it in sources/.
- Retrieved the founding catalogue and isolated PC-006300 in problem.json.
- Problem requires both a finite-size correction and larger-cell validation at fixed density and temperature across multiple liquid coupling/degeneracy regimes. Verification is expert review; no checker or package is specified.
- GitHub issue search for PC-6300 returned zero matches (snapshot sources/issues.json).
- Retrieved current openai/math README and contents index for mathematical-tool audit.
- No public posting is authorized. Local research and submission preparation are authorized.
- Initial shell probe showed python absent; use python3.

## Sources and available data

- Read both source papers in full-text/PDF: arXiv:2601.14989v2 (29 May 2026), arXiv:2607.11406v1 (13 July 2026). Source archives contain TeX and figures, not numerical tables.
- Their data citations are placeholders. A DataCite title search found the actual deposits: DOI 10.14278/rodare.4982 (26 August 2026) and DOI 10.14278/rodare.5025 (16 September 2026). Retrieved all 38 files and verified their published MD5 checksums.
- Data include structure factors and pointwise error bars for N=14,34,44,54,70, and dielectric-theory curves; no direct energy estimators or covariance matrices are deposited. This distinction must be kept explicit in validation.
- A Crossref lookup identified the final second-paper DOI 10.1002/andp.70293. Publisher HTML request returned HTTP 403. The open arXiv version and data deposit are readable.
- openai/math catalogue audited for Ewald/Poisson/Monte Carlo/electron-gas/finite-size tools. No directly applicable validated implementation found; no theorem from its manuscripts is assumed.
- Mathematical route: derive the sum-minus-integral defect with Ewald self/background terms; enforce the finite-T slope while retaining the plasmon crossover; test using independent larger-cell tabulations.

## First numerical construction and simulation audit

- Implemented Ewald-consistent Δ_N[S_*], a plasmon-aware interpolator, exact square-lattice degeneracies and analytic x^-3 tails. Numerical checks recover C_M=-3.900264920001956, independent of Ewald split; Gaussian analytic integrals agree within 2.6e-12. The N^-3/2 coefficient agrees with 4 zeta(3/2) beta_D(3/2)/(4 pi^(3/2))=0.4055805301089.
- Five fixed-(rs,theta) public-data comparisons were run using HNC, STLS and RPA with common smooth cutoff windows. Four HNC cases show a smaller estimated cell gap; (4,1) is unresolved. These are explicitly model-assisted energy reconstructions, not direct energy observations. Results: results/dielectric_validation.csv.
- Adverse result: interpolating the rs=50, theta=1 N=34 structure factor predicts N=70 poorly (corrected gap about 0.00379 in rs*v), worse than the raw model-assisted gap. N=14 is worse still. These failed fits are retained in results/strong_validation_exploratory.json; no convergence claim is made.
- Retrieved and built ISHTAR commit 7ded456da30e2e14896c185f7aff7a4c5c65d213. It requires Git metadata at runtime; the archive-only run crashed during metadata collection. Attached the actual fetched commit to the exact archive and reran.
- First pilot omitted canonical_PIMC=true and drifted in particle number. It was explicitly terminated and excluded (INVALID.txt). Second pilot used an excessive G-sector weight, produced no measurements, and was terminated for tuning. Third pilot uses canonical_PIMC=true and c_bar=1e-7; it samples the correct N_up=N_down=7 sector.
- Source audit found HDF5 write_all histories are cumulative per buffer slot because reset occurs only inside disabled legacy output. analyze_runs.py recovers actual samples by differencing consecutive buffers, verifies signs are ±1 and checks agreement against the independent accumulate means. Uncorrected history analyses are invalid.
- Added a local 2D-only build and exact cosine-paired reciprocal sum in vendor/ishtar. On 160000 random pairs at four split parameters and four cutoffs, max error=1.43e-14, scaled error=4.40e-16; pair evaluation is 3.5x faster. Original source and binary retained for comparison. Patch: results/ishtar_2d.patch.

- Further audit: create_k_vectors_2D picks one vector per radius, not all inequivalent D4 orbits at equal radius. Public radial reconstruction additionally assumes finite-cell isotropy, so it cannot certify the total energy. Documented in derive.md.
- Canonical pilot completed: N=14, rs=10, theta=4, P=40, 10000 recorded samples, mean sign 0.9456; rs*v=-0.914006 with blocking standard error around 0.0018–0.0020. Not enough for a final conclusion.
- Optimized build exactly reproduces first 1000 original-chain sign samples and signed potential samples to 5.4e-15; the comparison uses the same seed, so is a code-equivalence check, not independent data.
- Campaign 1 launched with four independent seeds: N=14/34/54 at P=40 plus N=14 at P=80, all rs=10, theta=4, 50000 equilibration updates and 100000 measurements each. Live driver handle recorded by exec; state files record actual subprocess PIDs.

## Literature and scope audit

- Retrieved official PC-006300 task.md, tests/README.md, Dockerfile and task.toml using pre-existing authorized Hugging Face credentials (credentials never output or stored in task materials). Files and SHA-256 hashes are in official/. The task matches the catalogue, imposes no literature cutoff, and explicitly has no machine checker.
- Corrected an initially guessed arXiv ID for the 2021 finite-size paper: 2101.11316 is unrelated and is not cited. OpenAlex identifies DOI 10.1063/5.0045634 as arXiv:2101.11364, which was downloaded and read. Its Eq. (20) is the established 3D sum–integral correction; Eq. (22) treats intrinsic finite-size changes. The general scheme is prior art, not claimed novel here.
- Tail sensitivity: HNC cutoff/tail variants shift absolute trial energies by 0.00061–0.00279 in rs*v, but Δ_34 by <=1.2e-6 and Δ_54 by <=7.2e-6 across the five states. See results/tail_sensitivity.json. This supports applying the correction to directly measured energies rather than relying on model absolute energies.
- Fixed Ewald cutoff audit against r_index=20,k_index=6 over 10000 pairs gives maximum |L δV_pair|=6.45e-10 (working r_index=10,k_index=3,alpha=sqrt(pi)).

- Derived a second asymptotic diagnostic: in the classical Debye limit, q_min<<q_D requires N>>pi theta²/rs², independently of the thermal-plasmon N>>16pi rs²/theta⁴ requirement. At rs=1,theta=4, the former scale is ~50; this explains why the leading thermal term alone overcorrects the 34-electron mesh even though the quantum crossover is small.

- Prepared a second direct-energy regime rs=30,theta=1; its short N14 P80 pilot is queued behind the actual campaign-1 N14 P40 process using verified PID/start-time/cwd identity, then a successful completion marker. Full phase-2 plan remains unlaunched pending tuning.

## Direct-energy campaign progress and diagnostics

- Completed N14 P40 rs10 theta4 production: 100000 samples, rs*v=-0.9144829, conservative blocking SE ~0.0006527, sign .9676. HNC correction gives -0.8993537. This single case does not establish convergence.
- The N34 original run aborted at ~48000 samples with HDF5 lock contention caused by an analyst live-file read. No longer read live HDF5. analyze_runs.py now refuses if an ISHTAR process has that folder as cwd; snapshot/structure scripts skip unfinished runs. Interrupted data preserved and annotated; a fresh independent N34 run is active.
- New optional Ewald smooth table: subtract central1/r analytically, interpolate regular part with tensor cubic Lagrange, restore1/r exactly. h=1/1024, padded512-square quartercell. Conservative analytic truncation/interpolation bound <1.788e-10 in L*pairenergy; ordinary floating arithmetic evaluation, not interval certification. 100000randompair tests max2.182e-11; edge/near-origin probes also checked. Table cached once per process after initial repeated-build pilot was stopped.
- Table trajectory check (same seed,1000measurement): identical signs; max cumulative-potential-buffer difference2.078e-9. Direct samples agree much more closely than statistical tolerance. Binary hashes and patches retained in results/build_manifest.json.
- The rs30theta1 pilot initially had no exchange mixing; another c_bar setting spent ~125x as long in G as Z. Both excluded. Retuned mu=-.05,c_bar=5e-10,m_open=.5 at N14P80 produced10000samples in65s, sign.8988, rs*v=-1.0301584, blockingSE~.00058; hundreds of open updates and >11000accepted swaps.
- Campaign2 active: rs30theta1,N14/34/54 atP80 plusN14P160,200000samples each,50000equilibration updates, cachedtablebinary, sequential jobs to respect fourCPUlimit. It measures direct energies; S(q) measurement disabled for throughput (published HNC/PIMC used for model).
- Additional campaign1 fast driver active: replacementN34 P40 seed633034 then independentN14P40 seed633014,100000samples each with cachedtable. Existing N14P80 andN54P40 original runs continue.

## Continuation: completed-chain analysis and prospective tests

- Classified preceding goal turn as progress: new derivation/code, original-data checks and simulations changed authoritative state; current processes revalidated through /proc.
- Added covariance-aware block-jackknife and autocorrelation/half/quarter diagnostics for completed chains only. First rs10 theta4 N14P40 chain: integrated energy tau~6.4 samples, half-difference z=-0.27.
- Fresh N34P40 100000-sample chain completed: rs*v=-0.905750253, conservative blockingSE .0008209, sign .9043. Corrected E=-.89964658, consistent with N14 corrected -.89935371. Its energy tau~17.1 samples, half-difference z=-1.42.
- N14P80 completed: rs*v=-.914568292, conservativeSE .0007266, sign.9611. Difference fromP40 -.00008535, unresolved at this precision; it is not a strict systematic-error bound.
- Froze prospective predictions for NEW independent N54P40seed634054/N54P80seed634080, before reading those histories. HNC constant corrected-energy fit ofN14/N34: E_inf=-.899467154±.000510903 statistical; predicted rawN54=-.903282679. Model alternatives and explicit caveats recorded in results/prospective_rs10_t4_predictions.json. Earlier different partialN54 run had been inspected; this is transparently disclosed.
- New large-cell check driver exec52848: N54P40 thenN54P80,200000samples each, cachedtable, independentseeds, no S(q) measurement. OriginalN54P40 continues independently.

## Resumption of session 01a24a12-78fe-7360-a558-243b0de70e35

- Recovered the original objective: solve PC-6300, including multi-regime
  larger-cell validation and reproducible expert-review materials. Prior work
  made scientific progress; it did not complete the goal.
- Initially observed four old ISHTAR processes alive. Subsequent repeated ps
  and /proc observations found them absent, and their exec handles were
  unknown. Their exact termination cause was not observed. Preserved their
  job_state_before_resume.json and all data; marked the four unfinished runs
  interrupted. No live HDF5 was opened.
- Launched `campaign_resume.json` under exec session 70940, four workers,
  seven fresh seeds: rs10/Theta4 N54P80; rs30/Theta1 N34P80, N70P80,
  N14P160, N54P80, N34P160, and an independent N14P80 replica. The last
  three queue behind the first four. The already completed N54P40 holdout
  was retained and analyzed.
- Prospective N54P40 result: E=-0.9033705422, conservative block SE=.0005576865,
  mean sign .85379, energy tau~25 samples. Frozen HNC raw prediction was
  -.9032826789 with training SE .0005109030; residual -.0000878633 with
  combined SE .0007563307 (z=-.116). The earlier frozen prediction record
  was not changed. A separate hashed mapping carries its N54P80 prediction
  to the fresh replacement chain before any replacement history was opened.
- Independent rs10/Theta4 N14P40 replica completed: E=-.9136637680, SE about
  .000680, consistent with the original -.9144829419. Pooled N14/N34/N54
  at P40 yield corrected HNC E=-.89927877 with statistical SE .00032953;
  this is explicitly an exploratory all-cell fit, distinct from the holdout.
- Completed rs30/Theta1 N14P80: E=-1.0305242384, mean sign .94014.
  Froze HNC predictions using this single small cell before reading any
  larger-cell phase-2 history: E_inf=-1.0278852485; raw N34=-1.0287268533,
  N54=-1.0283717087, N70=-1.0282453416. Initial training block SE .00012162;
  the later maximum-block/jackknife diagnostic is .00013525. A single small
  cell need not have negligible intrinsic error, so these are tests, not facts.
- Added validate_direct.py, direct_validation.md, and results/direct_validation.json.
  Only complete production runs are admitted, with canonical ensemble, full
  count, signed-buffer consistency, hashes, independent seeds, replica tests,
  time-step differences, and separate frozen-prediction checks. Published
  average-sign checks use Annalen_Fig6a and record its independent P=200.
- Strengthened analyze_runs.py to reject incomplete/interrupted states and
  require the success marker and full measurement history, even when no
  process is visible. Checked rejection on a live and an interrupted run;
  synthetic signed numerator/denominator cancellation gives zero ratio error.
- Evaluated 36 origin-match/tail variants per reference theory. HNC correction
  spans at N14/N34/N54/N70 are 3.36e-5/3.35e-6/8.36e-6/1.68e-6 for (10,4)
  and 1.36e-5/4.49e-6/4.86e-6/2.26e-6 for (30,1). These are sensitivity
  ranges, not guarantees of model accuracy. The larger RPA spread is retained.
- Added the conditional signed-path expectation perturbation inequality to
  ewald_interpolation_bound.md; a potential interpolation bound by itself
  cannot certify the error in an unbounded signed observable.
- The web tool returned no content when reopening the arXiv source. Used the
  previously downloaded primary-source TeX/data with their retained identity;
  made no fresh literature-completeness or novelty claim.
- Generated and visually inspected `results/direct_energy_validation.png` and
  the matching PDF via plot_direct_validation.py. Pending stronger-coupling
  validation is explicitly labeled; curves show frozen predictions, not missing
  observations. Source/result hashes captured in resume_snapshot_manifest.json.
- Completion audit at this checkpoint: correction derivation/implementation
  and (10,4) N54 holdout have direct evidence. Broader (30,1) cell convergence,
  fine-P large-cell tests, phase-2 replicas, and final reviewed report/submission
  remain incomplete. The goal remains active while verified exec70940 runs.

## Follow-up turn: prior art and quantitative validation criteria

- Classified the preceding goal turn as progress: independent holdout analysis,
  fresh simulations, sensitivity results and guarded analysis changed evidence.
  Revalidated exec70940 and its four live child identities; no restarts.
- Read Drummond et al. 2008 arXiv:0806.0957v2 full text/source and Azadi et al.
  arXiv:2610.27761v1 full HTML. Added the established 2D zero-temperature
  N^-5/4 law to attribution. The older general Eq.59 is used for comparison;
  its specialized density expression is not adopted. Located the 2014 erratum
  landing page; publisher PDF returned403 and harvest returned401, so its
  content remains uninspected. Stopped those routes; no authentication used.
- Independently recomputed square coefficient3.985010481627820818 using the
  Riesz Fourier transform and Epstein zeta. New Gaussian-regulated sum test
  after subtracting the q^2 term converges to within1e-4 relative atN4096.
  Results in zero_temperature_coefficient_check.json. This is a convention
  check, not a new physical-validation regime.
- Added a covariance-preserving cell-gap suppression diagnostic: maximize
  |rawgap+deterministic_correction_shift|/|rawgap| over the rawgap's statistical
  interval when it excludeszero. This quantifies whether observed cell-size
  differences are suppressed; it cannot certify an absolute thermodynamic bias.
- Tightened progress-log parsing so a concurrently written partial denominator
  is not displayed as a completed progress record.

## Two-cell residual and prospective larger-cell tests

- Fresh runs from `campaign_resume2.json` completed for (10, 4) N=54 P=80
  and (30, 1) N=14, 54 and 70 at P=80 and N=34 at P=160. They brought the
  admitted set to 13 histories. Lossless archives were verified against the
  analysis SHA-256 values. Interrupted histories remain outside that set.
- At (10, 4) the original HNC holdout is consistent with the independent N=54
  energy at P=40 and with the conditional comparison at P=80. At (30, 1)
  and P=80, the HNC correction reverses the N=14 to N=70 gap and leaves a
  difference of -0.00098858. Two independent N=14 seeds are consistent within
  their combined errors. P=80 to 160 leaves a residual N=14 to 34 gap.
- Used the earlier evidence to choose a residual proportional to 1/N after
  the mesh correction. Froze predictions for (10, 4) N=74 P=80 and (30, 1)
  N=98 P=80 and N=70 P=160 before launching four fresh histories. The two
  N=98 replicas use independent seeds. The previously observed N=70 P=80
  result informed the design of the fresh P=160 check.
- The (10, 4) N=74 P=80 target finished with all 200,000 measurements.
  The frozen residual model predicts -0.90338682, measured -0.90189646,
  giving +0.00149036 (95% interval [-0.00009124, +0.00307196]). The raw
  N=14 to 74 gap is +0.01267183. Its corrected-to-raw upper ratio is 0.3114
  after rounding up. The HNC-only fixed-pair prediction has a smaller
  point residual, +0.00101350. N=74 sign is 0.83435 and the half difference
  is 1.30 combined standard errors. The archived bytes were verified.
- Both (30, 1) N=98 P=80 replicas completed with 200,000 measurements each.
  Their energies differ by +0.00042846 ± 0.00026132, and their mean signs
  differ by +0.11767 ± 0.10454 (one statistical SE). The pooled energy
  -1.02870907 differs from the frozen prediction by +0.00001715 (95%
  interval [-0.00050683, +0.00054113]). The raw N=14 to 98 gap is
  +0.00166629 and the conservative upper ratio is 0.4762 rounded up.
  The fixed-pair HNC-only and thermal-only baselines miss N=98 within their
  stated 95% intervals. Both archives preserve the original file digests.
- The (30, 1) N=70 P=160 history finished with 200,000 measurements.
  The measured -1.02881512 differs from its frozen prediction by -0.00004810
  (95% interval [-0.00063876, +0.00054256]). The raw N=14 to 70 gap is
  +0.00167444 and the conservative upper ratio is 0.669 rounded up. Relative
  to N=70 P=80, the energy shift is +0.00026992 (95% interval
  [-0.00028024, +0.00082008]). The N=14 to 70 gap shifts by +0.00038413
  (95% interval [-0.00024985, +0.00101811]). The archive preserves the
  original digest. The final admitted set is 17 chains and 3,000,000 samples.

## Three time resolutions and a third state

- Checked the matched-slope mesh error bound against eight direct lattice
  sums. The exact Debye-Hückel crossover gives 0.755368 times the leading
  thermal term at (1,4) and N=34. Added the fixed-cell primitive-action
  convergence argument and a two-cell intercept bound conditional on
  the size remainder.
- All four `campaign_time_convergence.json` jobs completed and their lossless
  archives passed full decompression checks. At (10,4) the P=80 to 160
  change in the N=14 to 54 gap was -0.00069919, with 95% interval
  [-0.00300212, +0.00160374]. At (30,1), the N=14 to 34 gap at P=320 was
  +0.00085806 with SE 0.00019129. The P=160 to 320 change was -0.00053024
  with interval [-0.00107663, +0.00001616]. The conservative upper ratios
  of the last time-step gaps to the finer raw gap are 0.425 and 2.739.
- Fit the residual size exponent within each state and P. The data admit
  several powers. Joint size and time point estimates across the reported
  powers span [-0.90176323, -0.89986411] at (10,4) and
  [-1.02975363, -1.02847648] at (30,1). Each confidence interval in the
  report is conditional on its chosen fit.
- At (30,4), the N=14 and 34 training runs at P=80 finished, and their
  prediction for N=54 was frozen at -1.00013266 before launching seed
  640454. The measured -0.99938093 gives a residual +0.00075172 and 95%
  interval [+0.00002231, +0.00148114]. The conservative upper ratio to the
  N=14 to 54 raw gap is 0.467. The original predictions at all three earlier
  targets retain their original bytes and training history digests.
- At (30,4) and N=34, independent P=80 signs were 0.99835 and 0.99865.
  The P=200 history gives 0.99535, within 0.43 combined standard errors
  of the published P=200 value. The P=80 replica energies differ by
  0.00069275 (95% interval [+0.00007853, +0.00130698]). Pooling them in a
  retrospective check gives a target residual of +0.00028355 with 95%
  interval [-0.00031333, +0.00088042]. All nine follow-up histories
  completed with 200,000 measurements each, bringing the admitted set to
  26 chains and 4,800,000 measurements.
- Rechecked the live joining instructions on 7 December. Updated the issue
  draft for the added AI trajectory field. The local redacted excerpt includes
  selected scientific calls and outputs from the two Codex sessions.
