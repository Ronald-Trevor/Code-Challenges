import re

def is_mirror(str1, str2):
    str1 = re.sub(r'[^a-zA-Z0-9]', '', str1)
    str2 = re.sub(r'[^a-zA-Z0-9]', '', str2)
    if str1[::-1] == str2:
        return True
    else:
        return False

print(is_mirror("Hello World", "dlroW-olleH"))