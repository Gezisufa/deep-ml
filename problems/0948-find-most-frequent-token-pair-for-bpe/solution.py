def most_frequent_pair(sequences):
    """
    Args:
        sequences: list[list[int]] - list of token ID sequences
    Returns:
        tuple(int, int) or None - the most frequent adjacent pair, with ties
        broken by first appearance. Returns None if no pair exists.
    """
    d = {}
    
    for seq in sequences:
        for i in range(len(seq) - 1):
            if seq[i] is None or seq[i+1] is None: continue
            elif (seq[i],seq[i+1]) not in d:
                d[(seq[i],seq[i+1])] = 1
            else:
                d[(seq[i],seq[i+1])] += 1

    if not d: return None
    sorted_d = sorted(d.items(), key=lambda item: item[1], reverse=True)

    
    return sorted_d[0][0]