import matplotlib.pyplot as plt
import numpy as np  

#numpy arrays are faster than python lists
x = np.array([2023, 2024, 2025, 2026])

y = np.array([10, 15, 30, 25])

plt.plot(x, y, marker='o')

plt.show()


