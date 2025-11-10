def count_words(book_contents):
    words = book_contents.split()
    return len(words)

def count_characters(book_contents):
    char_counts = {}
    
    for i in book_contents.lower():
        if i in char_counts:
            char_counts[i] += 1
        else:
            char_counts[i] = 1
    return char_counts