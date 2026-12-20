def word_freq(text):
    
    text_lower = text.lower()
    
    res = {}
    
    for word in text_lower.split():
        
        if word in res:
            res[word] += 1
        else:
            res[word] = 1

    return res