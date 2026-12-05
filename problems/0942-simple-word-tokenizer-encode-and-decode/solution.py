import re

def encode(text, vocab: dict) -> list[int]:
    en = re.findall(r"\w+|--|[^\w\s]", text) #encoded text
    out = []

    for token in en:
        if token in vocab:
            out.append(vocab[token])
        else:
            out.append("missing data in vocab")
    
    return out

# vocab = {'hello': 0, 'world': 1, ',': 2, '!': 3}
# print(decode([0, 2, 1, 3], vocab))

def decode(ids: list[int], vocab: dict) -> list[int]:
    out = []
    inv_vocab = {v:k for k,v in vocab.items()}

    for i in ids:
        out.append(inv_vocab[i]) 
    
    return re.sub(r"\s+([,.?!\"()\'])", r"\1", " ".join(out))
    