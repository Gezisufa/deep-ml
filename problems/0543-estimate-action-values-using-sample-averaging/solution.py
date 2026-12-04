# Cell 1
def sample_average_action_values(k: int, actions: list, rewards: list) -> tuple:
    """
    Estimate action values using sample averaging.
    
    Args:
        k: Number of possible actions (labeled 0 to k-1)
        actions: List of actions taken at each time step
        rewards: List of rewards received at each time step
        
    Returns:
        Tuple of (Q, N) where Q is estimated values and N is selection counts
    """

    avg = [0.0] * k
    N = [0] * k

    for i in range(len(actions)):
        q = actions[i]
        reward = rewards[i]

        N[q] += 1
        avg[q] += (reward - avg[q]) / N[q]

    return avg, N