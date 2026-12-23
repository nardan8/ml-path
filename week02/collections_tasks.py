def unique(items):
    """ Returns a new list without duplicates. """
    res = []
    for i in items:
        if i in res:
            continue
        res.append(i)
    return res

print(unique([3, 1, 3, 2, 1]))

def invert(d):
    """Keys become values and values become keys.
    When two keys have the same value old key replaces by new key,
    because dict keys not allowed duplicates, but values can."""
    res = {value: key for key, value in d.items()}
    return res

print(invert({"hello": 5, "python": 6, "world": 5}))

print(unique.__doc__, invert.__doc__) # Docstring must be inside of function.
# res = {} was nothing useful because on the next line assigned another dict to res, but not added into existing.

t = (1, 4)
print(t[0])

d = {"b": 1, "a": 2, "c": 3}
print(list(d))