def is_pangram(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    lower_text = text.lower()

    for letter in alphabet:
        if letter not in lower_text:
            return False

    return True