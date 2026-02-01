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

#Labesls
plt.title("Yearly Data Overview", fontsize=20, fontweight='bold', family='serif', color='purple', loc='center', pad=20)
plt.xlabel("Year", fontsize=16, fontweight='bold', family='serif', color='brown', labelpad=15)
plt.ylabel("Values", fontsize=16, fontweight='bold', family='serif', color='brown', labelpad=10)

plt.tick_params(axis='both', labelsize=12, rotation=45, colors='blue')

plt.plot(x, y1, color='green', **line_sytle)
plt.plot(x, y2, color='blue', **line_sytle)   

plt.xticks(x)
plt.show()


