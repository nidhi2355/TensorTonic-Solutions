import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    res= 0.0
    for i in range(len(A)):
        res+= A[i][i]

    return res