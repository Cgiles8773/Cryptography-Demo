_table = str.maketrans(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "bcdefghijklmnopqrstuvwxyzaBCDEFGHIJKLMNOPQRSTUVWXYZA",
)

# Dictionary of English-language letter frequencies.
frequencies = {"A": .08167, "B": .01492, "C": .02782, "D": .04253, "E": .12702, "F": .02228,
     "G": .02015, "H": .06094, "I": .06966, "J": .00153, "K": .00772, "L": .04025,
     "M": .02406, "N": .06749, "O": .07507, "P": .01929, "Q": .00095, "R": .05987,
     "S": .06327, "T": .09056, "U": .02758, "V": .00978, "W": .02360, "X": .00150,
     "Y": .01974, "Z": .00074}

def shift(input: str, shift: int) -> str:
    for r in range(0, shift):
        input = input.translate(_table)
    return input

def shiftByColumn(input: str, step: int, shift: int) -> str:
    result = list(input)
    for i in range(0, len(result), step):
        for r in range(shift):
            result[i] = result[i].translate(_table)
    return ''.join(result)

def scoreChiSquaredFrequency(input: str) -> float:
    sum = 0
    input = input.upper()
    length = len(input)
    for letter in frequencies.keys():
        observed = input.count(letter)
        expected = frequencies[letter] * length
        sum += ((observed - expected) ** 2) / expected
    return sum