def word_freq(text):
    """Return a dict of word counts, case-insensitive. 
    Hyphens and apostrophes will be removed."""
    text_lower = text.lower()
    res = {}
    for word in text_lower.split():
        word_without_punctuation = "".join(ch for ch in word if ch.isalnum()) 
        if word_without_punctuation == "": 
            continue       
        res[word_without_punctuation] = res.get(word_without_punctuation, 0) + 1
    return res

print(word_freq("the cat and The dog"))
print(word_freq("Hello, hello! World."))
print(word_freq(""))
print(word_freq("cat - cat"))