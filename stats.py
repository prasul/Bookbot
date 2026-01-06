def get_book_text(filename):
    with open(filename) as f:
        return f.read()


def count_characters(text):
    counts = {}

    for char in text.lower():
        if char.isalpha():
            if char in counts:
                counts[char] += 1
            else:
                counts[char] = 1

    return counts


def sort_character_counts(char_counts):
    chars = []

    for char, num in char_counts.items():
        chars.append({"char": char, "num": num})

    def sort_on(item):
        return item["num"]

    chars.sort(reverse=True, key=sort_on)
    return chars

