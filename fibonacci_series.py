def fibonacci_sequence(sequence,n):    
    if n == 0:
        return []
    elif n == 1:
        return [sequence[0]]
    while len(sequence) < n:
        sequence.append(sequence[-1]+sequence[-2])

    return sequence

print(fibonacci_sequence([0,1],20))
print(fibonacci_sequence([21,32],1))
