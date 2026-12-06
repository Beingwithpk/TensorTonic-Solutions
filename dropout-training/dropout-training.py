import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    x=np.asarray(x,dtype=np.float64)
    if p==0.0:
        dropout_pattern=np.ones_like(x,dtype=np.float64)
        return x.copy(),dropout_pattern
    rand_vals=(
        rng.random(x.shape) if rng is not None else np.random.random(x.shape)
    )
    keep_prob = 1.0 - p
    dropout_pattern=(rand_vals>=p).astype(np.float64) / keep_prob
    output = x * dropout_pattern

    return output, dropout_pattern
    pass