def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def count_words(text):
    words = text.split()
    return len(words)

def sort_on(items):
    return items["num"]

def count_characters(text):
    character_dict = {}
    words_lower = text.lower()
    for character in words_lower:
        if character in character_dict:
            character_dict[character] += 1
        else:
            character_dict[character] = 1

    return character_dict

def convert_dict(dictionary):
    converted_list = []
    dictionary.items()
    for key, value in dictionary.items():
        if key.isalpha() == True:
            converted_list.append({"char": key, "num": value})


    converted_list.sort(reverse=True, key=sort_on)
    sorted_chars = converted_list
    return sorted_chars






    