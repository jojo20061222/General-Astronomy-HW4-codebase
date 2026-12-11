import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
radius_col = raw_data[:, 4]

plt.plot(age_col, radius_col)
plt.title("Age-Radius Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Log10 Radius $[\mathrm{R_\odot}]$")
plt.show()
