import math

def shannon_entropy(value: str) -> float:
    """
    Calcula la entropía de Shannon de un string.
    """
    if not value:
        return 0

    freq = {ch: value.count(ch) for ch in set(value)}
    length = len(value)

    entropy = 0
    for count in freq.values():
        p = count / length
        entropy -= p * math.log2(p)

    return entropy
