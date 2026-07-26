def to_binary(decimal):
    binary = ''
    n = decimal
    while decimal > 0:
        binary += str(decimal%2)
        print(binary)
        decimal = decimal // 2


    return binary[::-1]

print(to_binary(99))