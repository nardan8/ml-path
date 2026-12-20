def mean_of_positive(nums):
    """Returns None if there are no positive numbers.
    None is used because there might be only non positive numbers.
    Zero is excluded."""
    total = 0
    count = 0
    for n in nums:
        if n > 0:
            total += n
            count += 1
    if count == 0:
        return None
    return total / count # original code raised here ZeroDivisionError

print(mean_of_positive([1, 2, 3]))
print(mean_of_positive([-1, -2]))
print(mean_of_positive([]))
print(mean_of_positive([0, 4]))
print(mean_of_positive([-1]) + 10)