import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
temp_col = raw_data[:, 5]

plt.plot(age_col, temp_col)
plt.title("Age-Temperature Relation")
plt.xlabel("Age (years)")
plt.ylabel(r"Log10 Temperature$[\mathrm{K}]$")
plt.show()
