import numpy as np
import math
import matplotlib.pyplot as plt

# some constant used in the formula
k = 1.3806485279e-23                 # SI
P_e = 150                            # SI
Z_I = 2                              # no dimension?
Z_II = 1                             # no dimension?
pi = math.pi                         # no dimension
m_e = 9.1093837e-31                  # SI
h = 6.62607015e-34                   # SI
x_I = 13.6 * 1.602176634e-19         # 1eV := 1.6e-19, so this convert 13.6eV to SI
T = np.linspace(3000, 30000, 100)    # SI

# calculate N_HII / N_HI using Saha equation
frac = (2 * k * T / P_e) * (Z_II / Z_I) * (2 * pi * m_e * k * T / h ** 2) ** (3/2) * np.exp(-x_I / (k * T))
# N_HI / (N_HI + N_HII) = 1 / (1 + (N_HII / N_HI))
part_HI = 1 / (1 + frac)
part_HII = 1 - part_HI

# plot
plt.plot(T, part_HI, label=r"$N_\mathrm{H I}$ / $N_{\mathrm{H, total}}$")
plt.plot(T, part_HII, label=r"$N_\mathrm{H II}$ / $N_{\mathrm{H, total}}$")
plt.xlabel(r"Temperature $[\mathrm{K}]$")
plt.ylabel(r"Proportion of $N_\mathrm{H I}$ and $N_\mathrm{H II}$ (No dimension)")
plt.title(r"Temperature and Proportion Relation")
plt.legend()
plt.show()