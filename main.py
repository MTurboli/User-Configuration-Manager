def add_setting(dictionary_of_settings = {}, my_tuple = ('key', 'value')):
    lowering_tuple = (my_tuple[0].lower(), my_tuple[1].lower())
    if lowering_tuple[0] in dictionary_of_settings:
        return f"Setting '{lowering_tuple[0]}' already exists! Cannot add a new setting with this name."
    else:
        dictionary_of_settings.update([lowering_tuple])
        return f"Setting '{lowering_tuple[0]}' added with value '{lowering_tuple[1]}' successfully!"


def update_setting(dictionary_of_settings = {}, my_tuple = ('key', 'value')):
    lowering_tuple = (my_tuple[0].lower(), my_tuple[1].lower())
    if lowering_tuple[0] in dictionary_of_settings:
        dictionary_of_settings.update([lowering_tuple])
        return f"Setting '{lowering_tuple[0]}' updated to '{lowering_tuple[1]}' successfully!"
    else:
        return f"Setting '{lowering_tuple[0]}' does not exist! Cannot update a non-existing setting."


def delete_setting(dictionary_of_settings = {}, my_tuple = ('key')):
    lowering_key = my_tuple.lower()
    if lowering_key in dictionary_of_settings:
        dictionary_of_settings.pop(lowering_key)
        return f"Setting '{lowering_key}' deleted successfully!"
    else:
        return "Setting not found!"


def view_settings(dictionary_of_settings = {}):
    if dictionary_of_settings == {}:
        return "No settings available."
    else:
        output = "Current User Settings:\n"
        for key, value in dictionary_of_settings.items():
            output += f"{key.capitalize()}: {value}\n"
        return output

test_settings = {
    'user': 'tester'
}
