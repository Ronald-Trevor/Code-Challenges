def number_pattern(n):
    pattern =[]
    if not isinstance(n,int):
        return "Argument must be an integer value."
    if n < 1:
        return "Argument must be an integer greater than 0."
    for i in range(n):
        pattern.append(i+1)

    return " ".join(map(str,pattern))

print(number_pattern(12))