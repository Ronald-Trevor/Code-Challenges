def to_decimal(binary):
    decimal = 0
    j = 0
    binary_digits = [int(n) for n in str(binary)]
    i = len(binary_digits)
    while j < len(binary_digits):
        decimal += binary_digits[i-1] * 2**j
        j += 1
        i -= 1
    

    return decimal

print(to_decimal(1010))