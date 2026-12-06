import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    n= len(v)
    res= [[0]*n for i in range(n)]

    for i in range(n):
        res[i][i]= v[i]

    return res