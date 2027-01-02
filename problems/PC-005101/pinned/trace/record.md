# Public research excerpts

A default root solver stalled on the continued shape. A complex-step Jacobian required removing an inadvertent real cast. A three-vector iteration failed the tolerance within its step budget, so the final comparison oversamples equally with six vectors. Initial serial PCG calls reduced iterations but lost in elapsed time. Batching active columns changed that outcome at the largest resolution. See events.jsonl for the failures and remote outputs. All timings within each comparison use one CPU thread on the same server.
