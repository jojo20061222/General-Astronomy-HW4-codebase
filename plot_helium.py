import numpy as np
import math
import matplotlib.pyplot as plt


# some constant used in the formula
k = 1.3806485279e-23                 # SI
P_e = 150                            # SI
Z_I = 1                              # no dimension
Z_II = 2                             # no dimension
Z_III = 1                            # no dimension
pi = math.pi                         # no dimension
m_e = 9.1093837e-31                  # SI
h = 6.62607015e-34                   # SI
e = 1.602176634e-19                  # SI 
x_I = 24.6 * e                       # SI
x_II = 54.4 * e                      # SI
T = np.linspace(5000, 50000, 100)    # SI


def frac(z1, z2, x):
    return (2 * k * T / P_e) * (z2 / z1) * (2 * pi * m_e * k * T / h ** 2) ** (3/2) * np.exp(-x / (k * T))

# calculate N_HeII / N_HeI using Saha equation
frac1 = frac(Z_I, Z_II, x_I)
# calculate N_HeIII / N_HeII using Saha equation
frac2 = frac(Z_II, Z_III, x_II)
# a / (a + b + c) = 1 / (1 + b/a + c/a)
# c/a = (b/a) * (c/b)
partI = 1 / (1 + frac1 + frac1 * frac2)
# b / (a + b + c) = (b / a) * a / (a + b + c)
partII = partI * frac1
partIII = 1 - partI - partII

# plot
plt.plot(T, partI, label=r"$N_\mathrm{He I}$ / $N_{\mathrm{He, total}}$")
plt.plot(T, partII, label=r"$N_\mathrm{He II}$ / $N_{\mathrm{He, total}}$")
plt.plot(T, partIII, label=r"$N_\mathrm{He III}$ / $N_{\mathrm{He, total}}$")
plt.xlabel(r"Temperature $[\mathrm{K}]$")
plt.ylabel(r"Proportion of $N_\mathrm{He I}$ and $N_\mathrm{He II}$ and $N_\mathrm{He III}$ (No dimension)")
plt.title(r"Temperature and Proportion Relation")
plt.legend()
plt.show()