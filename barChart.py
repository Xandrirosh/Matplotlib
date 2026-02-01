import matplotlib.pyplot as plt
import numpy as np

categories = np.array(['Grains', 'Vegetables', 'Fruits', 'Dairy', 'Meat'])
values = np.array([30, 25, 15, 20, 10])

plt.bar(categories, values, color=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0']) #vertical bar chart
# Horizontal bar chart
# plt.barh(categories, values, color=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])   

plt.title('Food Category Distribution')
plt.xlabel('Food Categories')
plt.ylabel('Percentage (%)')

plt.show()