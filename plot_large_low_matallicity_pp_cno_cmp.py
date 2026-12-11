import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("large_low_matallicity_summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]
cno_col = raw_data[:, 19]

plt.plot(age_col, pp_col, label="p-p chain (low metallicity)")
plt.plot(age_col, cno_col, label="CNO cycle (low metallicity)")

raw_data = np.loadtxt("large_summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]
cno_col = raw_data[:, 19]
plt.plot(age_col, pp_col, label="p-p chain (normal metallicity)")
plt.plot(age_col, cno_col, label="CNO cycle (normal metallicity)")

plt.title("Luminosity comparison between low / normal matallicity")
plt.xlabel("Age (years)")
plt.ylabel(r"Luminosity $[\mathrm{L_\odot}]$")
plt.yscale("log")
plt.legend()
plt.show()