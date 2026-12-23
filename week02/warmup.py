nums = [10, 20, 30, 40, 50]
print(nums[1:3]) # [20, 30]
print(nums[:-1]) # [10, 20, 30, 40], starts from index 0 to first element (excludes) form the end.
print(bool([0])) # True, because list is non empty.
print(bool("")) # False, because the string is empty.
print(bool("False")) # True, because it is string type with "False" value, but not boolean type.
print(nums[::-1]) # reversed list