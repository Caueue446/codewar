def to_camel_case(text):
    new_text = ""
    maiuscula = False
​
    for char in text:
        if char == "-" or char == "_":
            maiuscula = True
        elif maiuscula:
            new_text += char.upper()
            maiuscula = False
        else:
            new_text += char
​
    return new_text