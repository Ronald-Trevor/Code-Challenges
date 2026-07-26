def space_jam(s):
    s=s.replace(" ","").upper()
    new_s = ""
    for i in s:
        new_s += i+"  "

    return f"{new_s}"

print(space_jam("tre vor WAMY"))
print(space_jam("free  Code             Camp"))