def clean_text(text):
    return " ".join(text.split())


def word_count(text):
    words = text.split()
    return len(words)


def change_case(text, mode="upper"):
    if mode == "upper":
        return text.upper()
    elif mode == "lower":
        return text.lower()
    else:
        return text