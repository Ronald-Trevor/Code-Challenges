def tribonacci_sequence(start_sequence, length):
    if length == 0:
        return []
    elif length == 1:
        return [start_sequence[0]]
    elif length == 2:
        return start_sequence[:2]
    
    while len(start_sequence) < length:
        start_sequence.append(start_sequence[-1] + start_sequence[-2]+start_sequence[-3])

    return start_sequence

print(tribonacci_sequence([10, 20, 30],2))

