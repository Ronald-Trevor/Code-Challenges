def square_root_bisection(number,tolerance = 1e-6,max_iterations=50):
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    if number == 0 or number == 1:
        print(f"The square root of {number} is {number}")
        return number

    low = 0 
    high = max(number,1.0)

    for iteration in range(max_iterations):
        if high - low <= tolerance:
            mid = (high+low)/2.0
            print(f"The square root of {number} is approximately {mid}")
            return mid

        mid = (low + high) / 2.0
        square_mid = mid * mid

        if square_mid < number:
            low = mid
        else:
            high = mid
    
    print(f"Failed to converge within {max_iterations} iterations")
    return None

print(square_root_bisection(0.001,1e-7,50))