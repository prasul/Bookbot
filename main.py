from stats import get_book_text, count_characters, sort_character_counts
import sys

if __name__ == "__main__":
    
    if len(sys.argv) < 2 :
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")

    text = get_book_text(path)

    words = len(text.split())
    print("----------- Word Count ----------")
    print(f"Found {words} total words")

    char_counts = count_characters(text)
    sorted_chars = sort_character_counts(char_counts)

    print("--------- Character Count -------")
    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

