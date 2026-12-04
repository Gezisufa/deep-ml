import numpy as np
import math

def log_softmax(scores: np.ndarray) -> np.ndarray:
    
    output = []
    total_e = 0
    max_score = max(scores)

    for score in scores:
        
        score_e = math.exp(score - max_score)
        output.append(score_e)
        total_e += score_e
    
    return [ math.log((x / total_e)) for x in output]