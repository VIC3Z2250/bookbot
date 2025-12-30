#Este es el primer proyecto que hago, leera los libros y dara informacion
from stats import count_words , count_characters, sort_on, sort_dict
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        Text = f.read()
        return Text
    
def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    num_words = count_words(book_text)
    Counted_ch = count_characters(book_text)
    sorted_Counted = sort_dict(Counted_ch)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for pairs in sorted_Counted:
        print(f"{pairs["char"]}: {pairs["count"]}")

main()