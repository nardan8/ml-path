
def mean_of_positive(nums):
    """ Returns the mean of positive numbers """
    total = 0
    count = 0
    for n in nums:
        if n > 0:
            total += n
            count += 1
    if count == 0: 
        return 0 
    else:
        return total / count # original code raised here ZeroDivisionError

print(mean_of_positive([1, 2, 3]))
print(mean_of_positive([-1, -2]))
print(mean_of_positive([]))