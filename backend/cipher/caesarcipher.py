import util.cipherUtil as shift

def decipher(input: str) -> list[tuple[float, str]]:
    results = []
    for r in range(0, 26):
        shiftedInput = shift.shift(input, r)
        results.append((shift.scoreChiSquaredFrequency(shiftedInput), shiftedInput))
    return sorted(results)

def encipher(input: str, shifts: int) -> str:
    shiftedInput = shift.shift(input, shifts)
    return shiftedInput