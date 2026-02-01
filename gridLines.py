import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 25, 30, 40])

plt.plot(x, y, marker='o', linestyle='solid', color='b')
    
plt.grid(axis='both', linestyle='--', linewidth=0.5, color='gray')
plt.show()