import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("structure_00068.txt")
radius_col = raw_data[:, 1]
luminosity_col = raw_data[:, 2]

plt.plot(radius_col, luminosity_col)
plt.title("Radius-Luminosidy Relation")
plt.xlabel(r"Radius $[\mathrm{R_\odot}]$")
plt.ylabel(r"Luminosity $[\mathrm{L_\odot}]$")
plt.show()