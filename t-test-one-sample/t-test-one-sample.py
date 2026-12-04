import numpy as np
import math

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    n=len(x)
    mean=np.mean(x)
    sum=0
    for i in x:
        sum+= (i-mean)**2
    s=math.sqrt(sum*(1/(n-1)))
    t=(mean-mu0)/(s/math.sqrt(n))
    return t
    pass