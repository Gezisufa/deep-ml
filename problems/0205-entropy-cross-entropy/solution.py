import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    output = []
    total_HP = 0
    total_HPQ = 0

    for index in range(len(P)):
        if P[index] == 0: continue
        total_HP += np.log(P[index])*P[index]

    output.append(-total_HP)

    for index in range(len(Q)):
        total_HPQ += np.log(Q[index])*P[index]

    output.append(-total_HPQ)
    #print(output)
    return tuple(output)
