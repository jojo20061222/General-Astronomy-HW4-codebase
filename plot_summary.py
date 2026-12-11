import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]
cno_col = raw_data[:, 19]
tri_alpha_col = raw_data[:, 20]

plt.plot(age_col, pp_col, label="p-p chain")
plt.plot(age_col, cno_col, label="CNO cycle")
plt.plot(age_col, tri_alpha_col, label="Triple-alpha reaction")
plt.title("Age-Luminosity from different source Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Luminosity$[\mathrm{L_{\odot}}]$")
plt.ylim(10 ** -2, 10 ** 6)
plt.yscale("log")
plt.legend()
plt.show()
