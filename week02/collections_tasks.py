"""Returns a new list without duplicates."""
def unique(items):
    res = []
    for i in items:
        if res.count(i) == 0:
            res.append(i)
    return res

print(unique([3, 1, 3, 2, 1]))

"""Keys become values and values become keys.
When two keys have the same value old value replaces by new value."""
def invert(d):
    res = {}
    res = {value: key for key, value in d.items()}
    return res

print(invert({"hello": 5, "python": 6, "world": 5}))