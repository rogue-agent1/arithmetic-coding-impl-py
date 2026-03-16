"""Arithmetic Coding — near-optimal entropy compression."""
from collections import Counter
from decimal import Decimal, getcontext
getcontext().prec = 50

def build_model(text):
    freq = Counter(text)
    total = len(text)
    cumulative = {}
    lo = Decimal(0)
    for c in sorted(freq):
        hi = lo + Decimal(freq[c]) / Decimal(total)
        cumulative[c] = (lo, hi)
        lo = hi
    return cumulative

def encode(text):
    model = build_model(text)
    lo, hi = Decimal(0), Decimal(1)
    for c in text:
        r = hi - lo
        clo, chi = model[c]
        hi = lo + r * chi
        lo = lo + r * clo
    return (lo + hi) / 2, model, len(text)

def decode(value, model, length):
    inv = {v: k for k, v in model.items()}
    chars = sorted(model.keys())
    result = []
    for _ in range(length):
        for c in chars:
            clo, chi = model[c]
            if clo <= value < chi:
                result.append(c)
                r = chi - clo
                value = (value - clo) / r
                break
    return "".join(result)

if __name__ == "__main__":
    text = "abracadabra"
    val, model, n = encode(text)
    print(f"Original: {text}")
    print(f"Encoded value: {float(val):.10f}")
    restored = decode(val, model, n)
    print(f"Decoded: {restored}")
    assert restored == text
    print("All tests passed!")
