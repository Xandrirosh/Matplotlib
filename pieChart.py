import matplotlib.pyplot as plt
import numpy as np

categories = np.array(['Computer Science', 'Mathematics', 'Physics', 'Biology', 'Chemistry'])
values = np.array([300, 250, 200, 150, 100])

colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0']

plt.pie(values,
        labels=categories, 
        autopct='%1.1f%%', # Display percentage on each slice
        startangle=140, # Start angle for better orientation
        explode=(0.1, 0, 0, 0, 0), # "explode" the 1st slice    
        shadow=True,
        colors=colors)

plt.title('Distribution of Students Across Majors')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

plt.show()