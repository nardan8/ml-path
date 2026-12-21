def add(x, items=[]):
    items.append(x)
    return items

print(add(1)) 
print(add(2)) # returns [1,2] because list creates once, and reuses in next function calls.

def add_fixed(x, items = None):
    """Returns list with first patameter. 
    Creates new list if the items parameter skipped."""
    if items is None:
        items=[]
    items.append(x)
    return items

print(add_fixed(1)) 
print(add_fixed(2))