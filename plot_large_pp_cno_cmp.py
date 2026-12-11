import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("large_summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]
cno_col = raw_data[:, 19]

plt.plot(age_col, pp_col, label="p-p chain")
plt.plot(age_col, cno_col, label="CNO cycle")
plt.title("Age-Luminosity Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Luminosity $[\mathrm{L_\odot}]$")
plt.yscale("log")
plt.legend()
plt.show()