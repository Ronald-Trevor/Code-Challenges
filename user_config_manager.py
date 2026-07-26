def add_setting(setting,pairs):
    pairs = tuple(pair.lower() for pair in pairs)

    if pairs[0] in setting:
        return f"Setting '{pairs[0]}' already exists! Cannot add a new setting with this name."
    else:
        setting[pairs[0]] = pairs[1]
        return f"Setting '{pairs[0]}' added with value '{pairs[1]}' successfully!"
    return setting

def update_setting(setting,pairs):
    pairs = tuple(pair.lower() for pair in pairs)

    if pairs[0] not in setting:
        return f"Setting '{pairs[0]}' does not exist! Cannot update a non-existing setting."
    else:
        setting[pairs[0]] = pairs[1]
        return f"Setting '{pairs[0]}' updated to '{pairs[1]}' successfully!"
    return setting


def delete_setting(setting,key):
    key = key.lower()

    if key not in setting:
        return f"Setting not found!"
    else:
        del setting[key]
        return f"Setting '{key}' deleted successfully!"
    return setting


def view_settings(setting):
    if not setting:
        return "No settings available."
    else:
        return f"Current User Settings:\n"+"\n".join(f"{key.capitalize()}: {value}" for key,value in setting.items())+"\n"
    
test_settings = {'theme':'dark','volume':'high','notifications':'enabled'}
print(add_setting({'age':'Rachael'},("name","TREVOR")))
print(view_settings(test_settings))