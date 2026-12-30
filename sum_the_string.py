import re

def string_sum(text):
    """
        This function is to return the sum of all numbers in a given string
    """
    numbers = [int(n) for n in re.findall(r'\d+', text)]
    return sum(numbers)

print(string_sum("a12b34c56d78e90f123g456h789i0j1k2l3m4n5"))
#should return 1653