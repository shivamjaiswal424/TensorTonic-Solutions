import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    matrix=np.array(A,dtype=float)
    n=matrix.shape[0]

    augmented=np.concatenate((matrix,np.eye(n)),axis=1)

    for column in range(n):
        pivot_row=column+ np.argmax(np.abs(augmented[column:,column]))

        if abs(augmented[pivot_row,column])<1e-12:
            return None

        augmented[[column,pivot_row]]=augmented[[pivot_row,column]]
        augmented[column]/=augmented[column,column]

        for row in range(n):
            if row!=column:
                factor=augmented[row,column]
                augmented[row]-=factor*augmented[column]

                


    return augmented[:,n:]
    