def build_vocab(tokens: list) -> dict[str, int]:
    """
    Build a vocabulary dictionary from a list of tokens.

    Args:
        tokens: list of string tokens

    Returns:
        Dict mapping each unique token (sorted) to a unique integer ID starting from 0.
    """
    out = {}
    i = 0
    for token in sorted(tokens):
        if token in out: continue
        else:
            out[token] = i
            i += 1 

    return out
