def replace_pair(sequences, pair, new_id):
    out = []

    for seq in sequences:
        out_i = []
        i = 0

        if len(seq) < 2:
            out.append(seq)
            continue
        
        while i < len(seq):
            if i == len(seq): 
                out_i.append(seq[i])
                continue
            if tuple(seq[i:i+2]) == pair:
                out_i.append(new_id)
                i += 2
            else:
                out_i.append(seq[i])
                i += 1
        out.append(out_i)

    return out
