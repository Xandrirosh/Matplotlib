import matplotlib.pyplot as plt
import numpy as np

scores = np.random.normal(loc=75, scale=10, size=100)
scores = np.clip(scores, 0, 100)  

plt.hist(scores, bins=10, 
                    edgecolor='black', 
                    color='skyblue', 
                    alpha=0.7)

plt.title('Distribution of Student Scores')
plt.xlabel('Scores')
plt.ylabel('Number of Students')
plt.grid(axis='y', alpha=0.75)
plt.show()
