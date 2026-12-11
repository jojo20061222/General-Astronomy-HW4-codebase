import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]

plt.plot(age_col, pp_col )
plt.title("Age-Luminosity from pp-chain Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Luminosity from p-p chain$[\mathrm{L_{\odot}}]$")
plt.show()
