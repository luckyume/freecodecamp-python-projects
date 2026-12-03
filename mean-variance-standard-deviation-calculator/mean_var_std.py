import numpy as np


def calculate(list):
    """Return mean, variance, std, max, min and sum of a 3 x 3 matrix.

    Each statistic is given as [per column (axis 0), per row (axis 1), whole matrix].
    """
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    stats = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum,
    }

    calculations = {}
    for name, func in stats.items():
        # .tolist() turns NumPy arrays and scalars into plain Python values
        calculations[name] = [
            func(matrix, axis=0).tolist(),
            func(matrix, axis=1).tolist(),
            func(matrix).tolist(),
        ]

    return calculations
