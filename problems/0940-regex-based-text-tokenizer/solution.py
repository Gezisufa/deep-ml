import re

def tokenize_text(text: str) -> list:
    output = []
    delimiters = ",.:;?!_()'-"

    l = 0
    r = 0

    while r < len(text):

        if text[r] == "-" and r + 1 < len(text) and text[r + 1] == "-":
            if l < r:
                output.append(text[l:r])

            output.append("--")

            r += 2
            l = r

        elif text[r] in delimiters or text[r].isspace():

            if l < r:
                output.append(text[l:r])

            if not text[r].isspace():
                output.append(text[r])

            r += 1
            l = r

        else:
            r += 1

    if l < r:
        output.append(text[l:r])

    return output