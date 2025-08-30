def large_power(base, exponent):
    """
    Returns True if base raised to exponent is greater than 5000, else False.
    """
    result = base ** exponent
    if result > 5000:
        return True
    else:
        return False


def divisible_by_ten(num):
    """
    Returns True if num is divisible by 10, else False.
    """
    if num % 10 == 0:
        return True
    else:
        return False



print(large_power(10, 3))   # False, since 10^3 = 1000
print(large_power(20, 3))   # True, since 20^3 = 8000


print(divisible_by_ten(100))  # True
print(divisible_by_ten(23))   # False
