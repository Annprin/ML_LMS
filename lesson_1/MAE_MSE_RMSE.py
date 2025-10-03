import numpy as np

s1 = input()
s2 = input()
l1 = s1.split()
l2 = s2.split()
y_true = np.array([float(i) for i in l1])
y_pred = np.array([float(i) for i in l2])
print("MSE:", "{:.2f}".format(np.mean((y_true - y_pred)**2)))
print("MAE:", "{:.2f}".format(np.mean(abs(y_true - y_pred))))
print("RMSE:", "{:.2f}".format(np.mean((y_true - y_pred)**2)**0.5))