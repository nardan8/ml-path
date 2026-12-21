def add(x, items=[]):
    items.append(x)
    return items

print(add(1)) 
print(add(2)) # returns [1,2] because default parameter created in the outer scope of add() function.

def add_fixed(x):
    """Returns list with given parameter value."""
    if items is None:
        items=[]
    items.append(x)
    return items

print(add_fixed(1)) 
print(add_fixed(2)) # returns [1,2] because default parameter created in the outer scope of add() function.