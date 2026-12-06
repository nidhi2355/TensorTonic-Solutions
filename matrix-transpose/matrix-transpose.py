import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n= len(A)
    m= len(A[0])

    res= [[0]*n for i in range(m)]

    for i in range(n):
        for j in range(m):
            res[j][i]= A[i][j]

    return res

    
