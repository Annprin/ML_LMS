import pandas as pd
import numpy as np


def dist(x, y):
    return np.sum((x - y) ** 2, axis=1) ** 0.5


n = int(input())
k = int(input())
data = pd.read_csv('penguins.csv')
data = data.dropna()
new_data = data[['bill_length_mm', 'bill_depth_mm']].to_numpy(copy=True)
x = new_data[n]
new_data = np.vstack((new_data[:n], new_data[n + 1:]))
d = dist(x, new_data)
res = new_data[np.argsort(d)[:k]]
for i in res:
    print(i)