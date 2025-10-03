import numpy as np


def snake(m, n):
    arr = np.array([])
    for i in range(m):
        if i % 2 == 0:
            if i == 0:
                arr = np.arange(n * i + 1, n * (i + 1) + 1, 1).reshape(1, n)
            else:
                arr = np.vstack((arr, np.arange(n * i + 1, n * (i + 1) + 1, 1)))
        else:
            arr = np.vstack((arr, np.arange(n * (i + 1), n * i, -1)))
    return arr