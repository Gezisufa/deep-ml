import math

def softmax(scores: list[float]) -> list[float]:
    
    output = []
    total_e = 0
    score_max = max(scores)

    for score in scores:

        score_e = math.exp(score - score_max)
        output.append(score_e)
        total_e += score_e

    return [x / total_e for x in output]  