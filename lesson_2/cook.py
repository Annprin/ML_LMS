import numpy as np
import math


def calculate(products, cook):
    cooks = np.array(cook)
    use = np.sum((products.T * cooks).T, axis=0)
    print(f'Молоко, литры: {math.ceil(use[0])}', 
          f'Яйца, штуки: {math.ceil(use[1])}', f'Мука, кг: {math.ceil(use[2])}', sep='\n')