def safe_int(text):
    """Returns an int. If the text can't be converted returns None instead of 0
     because if safe_int("abc") returned 0, the caller could not tell that text is not digit.""" 
    try:
        res = int(text)
    except ValueError:
        print("Text can't be converted to int")
        return None

    return res  

print(safe_int("42"))
print(safe_int("abc"))
print(safe_int(""))
print(safe_int("3.5"))
print(safe_int("0"))
print(safe_int("-5"))