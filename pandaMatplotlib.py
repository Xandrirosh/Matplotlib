import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df =pd.read_csv('data.csv')

type_count = df['Type1'].value_counts(ascending=True)

plt.barh(type_count.index, type_count.values, color='skyblue' , edgecolor='black')
plt.xlabel('Count')
plt.ylabel('Type1')
plt.title('Count of Each Type1 in Dataset')

plt.tight_layout() # Adjust layout to make everything fit without overlap
plt.show()