import math
from collections import Counter
from nltk.corpus import gutenberg
from nltk import ngrams
import nltk

# Class written with assistance from Claude AI
class NgramScorer:
    """
    Scores text by summing log10-probabilities of every consecutive n-gram,
    using frequencies built from the NLTK Gutenberg corpus.

    A higher (less negative) score means the text looks more like English.
    """

    def __init__(self, n: int = 4):
        self.n = n
        self.ngram_log_probs: dict[str, float] = {}
        self.floor_log_prob: float = 0.0
        self._build()

    def _build(self):
        nltk.download("gutenberg", quiet=True)

        # Concatenate all Gutenberg text, keeping only letters
        corpus = "".join(
            c.upper()
            for fid in gutenberg.fileids()
            for c in gutenberg.raw(fid)
            if c.isalpha()
        )

        counts = Counter("".join(gram) for gram in ngrams(corpus, self.n))
        total = sum(counts.values())

        self.ngram_log_probs = {
            gram: math.log10(count / total) for gram, count in counts.items()
        }
        # Unseen n-grams get a floor of 0.01 / total
        self.floor_log_prob = math.log10(0.01 / total)

    def score(self, text: str) -> float:
        """Sum of log10-probabilities of every n-gram in text (letters only)."""
        letters = "".join(c.upper() for c in text if c.isalpha())
        return sum(
            self.ngram_log_probs.get("".join(gram), self.floor_log_prob)
            for gram in ngrams(letters, self.n)
        )


# ---------------------------------------------------------------------------
# Key-length detection via Index of Coincidence
# ---------------------------------------------------------------------------

def _index_of_coincidence(text: str) -> float:
    """
    IoC for English ≈ 0.0667; random ≈ 0.0385.
    When we split ciphertext into k streams with the correct key length,
    each stream's average IoC rises back toward the English value.
    """
    n = len(text)
    if n < 2:
        return 0.0
    counts = Counter(text)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def find_key_length(ciphertext: str, max_len: int = 20) -> list[int]:
    """
    Returns key-length candidates 1..max_len sorted by how close the average
    per-stream IoC is to the English IoC (best candidate first).
    """
    ENGLISH_IOC = 0.0667
    letters = "".join(c.upper() for c in ciphertext if c.isalpha())

    scores: list[tuple[int, float]] = []
    for length in range(1, max_len + 1):
        streams = [letters[i::length] for i in range(length)]
        avg_ioc = sum(_index_of_coincidence(s) for s in streams) / length
        scores.append((length, abs(avg_ioc - ENGLISH_IOC)))

    scores.sort(key=lambda x: x[1])
    return [length for length, _ in scores]


# ---------------------------------------------------------------------------
# Key recovery: one Caesar stream at a time
# ---------------------------------------------------------------------------

def _caesar_decrypt(text: str, shift: int) -> str:
    return "".join(
        chr((ord(c) - ord("A") - shift) % 26 + ord("A"))
        for c in text
        if c.isalpha()
    )


def find_key(ciphertext: str, key_length: int, scorer: NgramScorer) -> str:
    """
    For a given key length, recover each key character by trying all 26 Caesar
    shifts on the corresponding interleaved stream and picking the highest
    n-gram score.
    """
    letters = "".join(c.upper() for c in ciphertext if c.isalpha())
    key = []
    for i in range(key_length):
        stream = letters[i::key_length]
        best_shift = max(range(26), key=lambda s: scorer.score(_caesar_decrypt(stream, s)))
        key.append(chr(best_shift + ord("A")))
    return "".join(key)


# ---------------------------------------------------------------------------
# Vigenère decrypt (given a known key)
# ---------------------------------------------------------------------------

def vigenere_decrypt(ciphertext: str, key: str) -> str:
    key = key.upper()
    result = []
    key_idx = 0
    for c in ciphertext:
        if c.isalpha():
            shift = ord(key[key_idx % len(key)]) - ord("A")
            base = ord("A") if c.isupper() else ord("a")
            result.append(chr((ord(c.upper()) - ord("A") - shift) % 26 + base))
            key_idx += 1
        else:
            result.append(c)
    return "".join(result)


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def break_vigenere(ciphertext: str, max_key_len: int = 20, scorer: NgramScorer | None = None, top_n: int = 5) -> list[dict]:
    """
    Breaks a Vigenère cipher automatically.

    Strategy:
      1. Rank key lengths 1..max_key_len by average per-stream IoC.
      2. For each viable key length, recover the key via n-gram scoring.
      3. Return the top_n results sorted by descending score.

    Pass a pre-built NgramScorer to avoid rebuilding the quadgram table on every call.
    Each result dict has keys: 'key', 'plaintext', 'score'.
    """
    if scorer is None:
        scorer = NgramScorer(n=4)
    candidates = find_key_length(ciphertext, max_len=max_key_len)

    letters = "".join(c for c in ciphertext if c.isalpha())
    # Require each stream to have at least n*2 characters so there are enough
    # n-grams to score reliably. Shorter streams produce near-random scores.
    min_stream_len = scorer.n * 2
    viable = [l for l in candidates if len(letters) // l >= min_stream_len]

    results = []
    for key_length in viable:
        key = find_key(ciphertext, key_length, scorer)
        plaintext = vigenere_decrypt(ciphertext, key)
        score = scorer.score(plaintext)
        results.append({"key": key, "plaintext": plaintext, "score": score})

    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_n]

def encipher(plaintext: str, key: str) -> str:
    key = key.upper()
    result = []
    key_idx = 0
    for c in plaintext:
        if c.isalpha():
            shift = ord(key[key_idx % len(key)]) - ord("A")
            base = ord("A") if c.isupper() else ord("a")
            result.append(chr((ord(c.upper()) - ord("A") + shift) % 26 + base))
            key_idx += 1
        else:
            result.append(c)
    return "".join(result)