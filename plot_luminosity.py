import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
luminosity_col = raw_data[:, 3]

plt.plot(age_col, luminosity_col)
plt.title("Age-Luminosity Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Log10 Luminosity $[\mathrm{L_\odot}]$")
plt.show()
