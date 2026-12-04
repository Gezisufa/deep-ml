import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    total_cs = []

    for index in range(len(true_labels)):
        for i in range(len(true_labels[index])):
            
            if true_labels[index][i] == 1:
                total_cs.append(predicted_probs[index][i])
    
    return -np.mean([np.log(max(x, epsilon)) for x in total_cs])