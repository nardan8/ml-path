def is_palindrome(s):
    """Returns whether the string palindrom or not.
    Ignores case, space and punctuations.
    For empty strings returns None"""

    s_cleaned = "".join(ch for ch in s if ch.isalnum())
    s_cleaned = s_cleaned.lower()

    if s_cleaned == "":
        return None

    return s_cleaned == s_cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("hello"))
print(is_palindrome(""))
print(is_palindrome("a"))