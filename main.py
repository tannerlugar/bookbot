from stats import count_words, count_characters

def get_book_text(filepath):
    with open(filepath) as f:
        book_contents = f.read()
    return book_contents

def main():
    book_contents = get_book_text("books/frankenstein.txt")
    word_count = count_words(book_contents)
    character_count = count_characters(book_contents)
    print(character_count)

main()
