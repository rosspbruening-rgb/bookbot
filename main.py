import sys
from stats import count_words
from stats import count_characters
from stats import convert_dict



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    book_path = sys.argv[1]
    
    text = get_book_text(book_path)
    num_words = count_words(text)
    print(f"Found {num_words} total words")
    character_dict = count_characters(text)
    sorted_chars = convert_dict(character_dict)
    for char in sorted_chars:
        print(f"{char["char"]}: {char["num"]}")

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()


main()