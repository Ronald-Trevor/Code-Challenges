import random

def generate_hex(color):
    color_codes = {
        "red": (255, 0, 0),
        "green": (0, 255, 0),
        "blue": (0, 0, 255)
    }
    
    if color in color_codes:
        dominant, other1, other2 = color_codes[color]
        other1_value = random.randint(0, other1)
        other2_value = random.randint(0, other2)
        if color == "red":
            return "{:02X}{:02X}{:02X}".format(dominant, other1_value, other2_value)
        elif color == "green":
            return "{:02X}{:02X}{:02X}".format(other1_value, dominant, other2_value)
        else:
            return "{:02X}{:02X}{:02X}".format(other1_value, other2_value, dominant)
    else:
        return "Invalid color"