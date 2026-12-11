import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("structure_00068.txt")

radius_col = raw_data[:,1]
epsilon_pp_col = raw_data[:,20]
epsilon_cno_col = raw_data[:,21]
epsilon_nuc_col = raw_data[:,19]

pp_per_nuc = epsilon_pp_col / epsilon_nuc_col
cno_per_nuc = epsilon_cno_col / epsilon_nuc_col

plt.plot(radius_col, pp_per_nuc, label=r"$\varepsilon_{\mathrm{pp}} / \varepsilon_{\mathrm{nuc}}$")
plt.plot(radius_col, cno_per_nuc, label=r"$\varepsilon_{\mathrm{cno}} / \varepsilon_{\mathrm{nuc}}$")
plt.title("Radius-Contribution Relation")
plt.xlabel(r"Radius $[\mathrm{R_\odot}]$")
plt.ylabel(r"Contribution (No Dimension)")
plt.legend()
plt.show()