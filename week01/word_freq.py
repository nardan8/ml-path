def word_freq(text):
    text_lower = text.lower()
    text_lower = text_lower.replace(",", "")
    res = {}
    for word in text_lower.split():        
        res[word] = res.get(word, 0) + 1

    return res

print(word_freq("the cat and The dog"))