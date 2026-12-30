import math
def fuel_to_add(current_gallons, required_litres):
    """
    Given the numbers of gallons of fuel currently in your airplane,
    and the required number of liters of fuel to reach your destination, 
    determine how many additional gallons of fuel you should add.

    1 gallon equals 3.78541 liters.
    If the airplane already has enough fuel, return 0.
    You can only add whole gallons.
    Do not include decimals in the return number.
"""

    required_gallons = required_litres / 3.78541
    gallons_to_add = math.ceil(required_gallons) - current_gallons

    return gallons_to_add if gallons_to_add > 0 else 0

print(fuel_to_add(1000,50000)) # return 0
