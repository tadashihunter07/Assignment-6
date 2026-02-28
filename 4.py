import re

def word_frequency(text):
    freq = {}
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq

# Example:
t = "Hello hello! It's me. Me, me?"
print(word_frequency(t))