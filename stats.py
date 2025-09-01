def count_words(file_contents):
	word_list = file_contents.split()
	return len(word_list)

def char_count(file_contents):
	letter_count = {}

	for word in file_contents:
		for letter in word:
			if letter.isalpha() == True:
				lower_letter = letter.lower()
				if lower_letter not in letter_count:
					letter_count[lower_letter] = 1
				else:
					letter_count[lower_letter] += 1

	return letter_count

def sort_on(items):
	return items["num"]

def sort_chars(letter_count):
	letter_list = []
	individual_sections = {}
	return_dictionary = {}
	for letter, num in letter_count.items():
		individual_sections = {}
		individual_sections["letter"] = letter
		individual_sections["num"] = num
		letter_list.append(individual_sections)
	letter_list.sort(reverse=True, key=sort_on)
	return letter_list


		
	
    