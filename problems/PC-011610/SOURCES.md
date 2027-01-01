# Sources and novelty comparison

## Primary source

- Liu, Mutreja and Yuen, *QMA vs. QCMA and Pseudorandomness*, arXiv:2411.14416v4 (7 Jan 2025), https://arxiv.org/abs/2411.14416. The single-permutation conjecture is Conjecture 4.4 in §4.3; the multi-permutation version is Conjecture 1.5 in §1.1. Both require forward and inverse permutation distributions to be δ-dense and ask for a `poly(T, log N)·poly(δ)` indistinguishability upper bound. In §1.1 the authors give a one-query-visible conditioned-permutation example whose forward law is dense but inverse law is not, and explicitly note that inverse density is necessary. Their cited classical special case is Coretti, Dodis and Guo, Claim 18; it is not a quantum theorem.
- Coretti, Dodis and Guo, *Non-Uniform Bounds in the Random-Permutation, Ideal-Cipher, and Generic-Group Models* (2 Feb 2023), https://cs.nyu.edu/~dodis/ps/ai-perms.pdf. Claim 18, p. 30, compares a classical adaptive distinguisher on a dense source with the corresponding fixed source; it does not state the quantum-to-uniform bound considered here.

## Comparison

The result here uses `P` uniform conditioned on `P(1)∈S`, rather than the paper’s example conditioning `P^{-1}(1)` to be even. This law is two-sided δ-dense: conditioning can increase any partial-table event by at most `1/p`, where `p=|S|/N`, and the single-assignment min-entropy loss is exactly `log_N(1/p)`. A one-query test has advantage `1-p`. The resulting exponent constraints `b_R≤1`, `a_R≥b_R` are not stated in the cited conjecture or its explicit inverse-density example.

| Source | Locator and established result | Relation to this packet |
|---|---|---|
| Liu, Mutreja and Yuen, arXiv:2411.14416v4 | Introduction, pp. 3–4; Conjecture 1.5 and its conditioned-permutation example. Their example conditions `P^{-1}(1)` to be even, is forward-dense for `δ=O(1/N)`, and fails inverse density; they state that inverse density is necessary. | Same conditioning-plus-one-query obstruction pattern, but their example does not satisfy the two-sided hypothesis. The present result is an independent extension to a two-sided-dense family and extracts necessary exponents for a monomial bound. The proof uses the standard conditioning inequality, so the extension is elementary. |
| Coretti, Dodis and Guo, arXiv/working paper | Claim 18, p. 30; classical adaptive dense-source comparison to the corresponding fixed source. | Does not give this quantum distinguishing calculation or the two-sided family. |
| Bostanci et al., arXiv:2511.09551v2 | §2, “History,” final paragraphs; repeats the dense-permutation conjecture as open. | No version of the conditioned-family calculation or the exponent restrictions was found in the checked text. |
| Physics Commons issue/contribution search | Exact padded `PC-011610` search over all GitHub issue states, title and body; live contribution snapshot dated 2027-01-01 16:19:16 GMT. | No exact prior solution/review/revision or issue was found. |

Novelty classification: the general conditioning estimate and one-query test are routine; proving that this selected family meets *both* density conditions and deriving the stated necessary exponent constraints is an elementary independent extension of the cited one-sided obstruction. No priority claim is made beyond these sources and the stated exact-ID search.

The 2025 preprint *Separating QMA from QCMA with a classical oracle*, arXiv:2511.09551v2 (17 Jan 2026), uses a different spectral-Forrelation construction for an unconditional oracle separation. It does not resolve the dense-permutation conjecture or the conditioned-family calculation here. The PC card cites this source as restating the open question; no matching derivation was found there.

## Exact Commons coverage

On 2027-01-01 UTC, exact all-state GitHub issue searches for `PC-011610` in title and body returned no results. The live `commons_contributions.json` snapshot (Last-Modified 2027-01-01 14:20:32 GMT) contains no exact PC-011610 solution, review or revision. The unrelated fuzzy hits for unpadded `PC-11610` were not matches.
