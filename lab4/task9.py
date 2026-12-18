import string


def word_frequency(text):
    counts = {}
    for word in text.split():
        clean = word.strip(string.punctuation).lower()
        if clean:
            counts[clean] = counts.get(clean, 0) + 1
    return counts