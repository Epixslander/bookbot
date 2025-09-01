from stats import count_words, char_count, sort_chars
import sys

def get_book_text(filepath):
	with open(filepath) as f:
		file_contents = f.read()
	return file_contents

def main():
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	else:
		book_location = sys.argv[1]
		file_contents = get_book_text(book_location)
		words = count_words(file_contents)
		letter_count = char_count(file_contents)
		sorted_count = sort_chars(letter_count)
		print("============ BOOKBOT ============")
		print(f"Analyzing book found at {book_location}")
		print("----------- Word Count ----------")
		print(f"Found {words} total words")
		print("--------- Character Count -------")
		for let in sorted_count:
			if let["letter"].isalpha() == True:
				print(f"{let['letter']}: {let['num']}")
		print("============= END ===============")

main()