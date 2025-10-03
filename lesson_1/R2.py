import numpy as np

s1 = input()
s2 = input()
l1 = s1.split()
l2 = s2.split()
y_true = np.array([float(i) for i in l1])
y_pred = np.array([float(i) for i in l2])
y = np.mean(y_true)
print("R2:", "{:.2f}".format(1 - np.sum((y_true - y_pred)**2) 
      / np.sum((y - y_true)**2)))