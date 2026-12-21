def is_palindrome(s):
    """Return True if the string is a palindrome, otherwise False.
    Ignores case, space and punctuation.
    For empty or punctuation-only text returns False because of absence of meaning."""

    s_cleaned = "".join(ch for ch in s if ch.isalnum())
    s_cleaned = s_cleaned.lower()

    if s_cleaned == "":
        return False

    return s_cleaned == s_cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("hello"))
print(is_palindrome(""))
print(is_palindrome("a"))
print(is_palindrome("   "))
print(is_palindrome("!!!"))