import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    
    if mode == "encode":
        tokens = re.split(r"([,.:;?_!\"()']|--|\s)", text)
        tokens = [token.strip() for token in tokens if token.strip()]

        unk_id = vocab["<|unk|>"]
        return [vocab.get(token, unk_id) for token in tokens]

    elif mode == "decode":
        inv_vocab = {v: k for k, v in vocab.items()}
        tokens = [inv_vocab[token] for token in text]

        out = " ".join(tokens)
        out = re.sub(r'\s+([,.?!\"()\'\:;])', r'\1', out)

        return out

    else:
        return "missing mode"
            