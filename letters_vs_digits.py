import re

def digits_or_letters(s):
    letters = ''.join(re.findall(r'[A-Za-z]', s))
    digits = ''.join(re.findall(r'\d', s))
    if len(letters) == len(digits):
        return "tie"

    elif len(letters) > len(digits):
        return "letters"

    elif len(letters) < len(digits):
        return "digits"

print(digits_or_letters("abc123"))