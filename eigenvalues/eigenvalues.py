import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    eigenvalues =np.linalg.eigvals(matrix)
    
    # Extract the real part (removes +0.j artifacts from floating-point precision)
    real_eigenvalues =  np.real(eigenvalues).astype(float)
    return np.sort(real_eigenvalues)