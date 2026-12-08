# Third-state exchange and time-step diagnostic

The $N=34$, $P=80$ training history at $(r_s,\Theta)=(30,4)$ gave mean
sign 0.99835 with block SE 0.000523. The published value at $P=200$ is
0.995878 with SE 0.000036. The two P values and rare negative-sign
episodes motivate a same-P replica and a fresh $P=200$ comparison.
[Published sign data](reference_data/rodare_5025/Annalen_Fig6a.txt)

The campaign adds independent seeds at $P=80$ and 200 for the same
canonical particle sector, density and temperature. The $P=200$ run
scales the worm-sector weight $c_{\rm bar}$ by $(80/200)^2$. Compare the
two $P=80$ histories in sign and interaction energy. Compare the $P=200$
history with the $P=80$ pool and with the deposited $P=200$ sign using
the correlated-block errors. Report the comparison at its statistical
resolution. It measures the time-step response of this cell. Estimating
the time-step response of a size gap requires at least two cell sizes.

The larger-cell test continues to use the original frozen prediction,
including only the original training seeds. The new histories diagnose
time and seed sensitivity and enter the retrospective all-cell fits.
