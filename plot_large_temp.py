import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("structure_00068.txt")

radius_col = raw_data[: ,1]
temp_col = raw_data[: ,5]

plt.plot(radius_col, temp_col)
plt.title("Radius-Temperature Relation")
plt.xlabel(r"Radius $[\mathrm{R_\odot}]$")
plt.ylabel(r"Temperature $[\mathrm{K}]$")
plt.show()