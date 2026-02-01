import matplotlib.pyplot as plt
import numpy as np  

#numpy arrays are faster than python lists
x = np.array([2023, 2024, 2025, 2026])

y1 = np.array([10, 15, 30, 25])
y2 = np.array([5, 7, 15, 10])

line_sytle = dict(
    marker='o',
    markersize=15,
    markerfacecolor='red',
    markeredgewidth=3, 
    markeredgecolor='black', 
    linestyle='solid', #dashed, dotted, solid
    linewidth=4, 
)

plt.plot(x, y1, color='green', **line_sytle)
plt.plot(x, y2, color='blue', **line_sytle)   
plt.show()


