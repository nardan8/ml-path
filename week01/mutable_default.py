def add(x, items=[]):
    items.append(x)
    return items

print(add(1))
print(add(2)) # returns [1,2] because list created at definition time, and in next function calls it mutates the list.

def add_fixed(x, items=None):
    """Returns list with first param.
    Creates new list if the items param skipped."""
    if items is None:
        items=[]
    items.append(x)
    return items

print(add_fixed(1))
print(add_fixed(2))