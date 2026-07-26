def new_array(arr1,arr2):
    new_arr = []
    for item in arr1:
        if item not in arr2:
            new_arr.append(item)

    for item in arr2:
        if item not in arr1:
            new_arr.append(item)

    return sorted(new_arr)

print(new_array(["Trevor","wamy","Apondi"],["Trevor","Ronie","Johana"]))