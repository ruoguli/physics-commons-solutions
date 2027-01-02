# Evidence-oriented English trajectory summary

- Started by reading the exact open problem, current workflow, and accepted partial issue #12264. The earlier benchmark evaluates one prescribed layout family; its claim is an accuracy survey and not a one-factor interface-location scan.
- Read full HTML of the posing paper plus the full related papers listed by #12264, focusing on Sec. IV.1.1 and Sec. V.4 of the posing paper. Those sections establish that physical-solution convergence is sensitive to transition positions, but the discussion leaves systematic layout design open.
- Built an initial layout scan. It exposed a confound: changing both endpoints changed the manufactured profile scale. Discarded that as the main claim and revised the experiment to fix the central field and worldtube width, moving one interface at a time.
- Replayed the fixed-profile baseline and moved-inner cases at two polynomial node counts. Errors fell under refinement but retained a roughly twentyfold contrast. A moved-outer control changed errors little.
- Ran a second high-m case; it did not exhibit the low-m error sensitivity. Kept it to block a universal interpretation.
- Independently replayed baseline and moved-inner low-m N=8 systems with SciPy GMRES. Error and residual values reproduced within rounding. Re-read the exact prior issue and checked the exact PC ID across all GitHub issue states; only #12264 appeared.
- Wrote a limited partial-result packet, included explicit limitations, built the two-page Paper Preview, and did not publish or push.
