import numpy as np
import matplotlib.pyplot as plt

raw_data = np.loadtxt("summary.txt")

age_col = raw_data[:, 1]
pp_col = raw_data[:, 18]
neutrino_col = raw_data[:, 22]

pp_sum = pp_col[68]
neu_sum = neutrino_col[68]
print(neu_sum, pp_sum, neu_sum / pp_sum)