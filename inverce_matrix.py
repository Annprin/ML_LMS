import numpy as np


X = np.array([[1, 1, 9, 6, 3],
              [1, 3, 1, 9, 6],
              [1, 6, 3, 1, 9],
              [1, 9, 6, 3, 1],
              [1, 1, 0, 1, 0]])
y = np.array([2,1,3,-1,1])
print(np.round(np.linalg.inv(X.T @ X) @ X.T @ y, 2))

# Заданные данные
X = np.array([[1, 1, 9, 6, 3],
              [1, 3, 1, 9, 6],
              [1, 6, 3, 1, 9],
              [1, 9, 6, 3, 1],
              [1, 1, 0, 1, 0]])

y = np.array([2, 1, 3, -1, 1])

# Вычисление (X^T X)^(-1) X^T y
w = np.linalg.inv(X.T @ X + np.eye(len(X.T))) @ X.T @ y

# Округление до двух знаков
w_rounded = np.round(w, 2)
print(w_rounded, w)