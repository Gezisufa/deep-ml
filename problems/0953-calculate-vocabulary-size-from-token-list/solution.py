def vocab_size(tokens, special_tokens=None):
    """Return the vocabulary size from a list of preprocessed tokens.

    Args:
        tokens: list[str] of preprocessed tokens
        special_tokens: optional list[str] of special tokens to include
    Returns:
        int: number of unique tokens in the combined vocabulary
    """
    out = {}
    for t in tokens:
        if t in out:
            out[t] += 1
        elif t not in out:
            out[t] = 1

    if special_tokens is not None:
        for t in special_tokens:
            if t not in out:
                out[t] = 1


    return len(out.keys())

