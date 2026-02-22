import settings

def word_info(word, letters):
    letter_set = set(letters)
    word_letter_set = set(word)

    is_a_word = word in all_words_set
    good_letters = word_letter_set.issubset(letter_set)
    has_center_letter = letters[0] in word
    long_enough = len(word) >= settings.MIN_WORD_LENGTH

    if is_a_word and good_letters and has_center_letter and long_enough:
        return {
            "formable": True,
            "pangram": word_letter_set == letter_set
        }

    return {
        "formable": False,
        "is_a_word": is_a_word,
        "good_letters": good_letters,
        "has_center_letter": has_center_letter,
        "long_enough": long_enough
    }


all_words_lis = []
all_words_set = set()
with open(settings.WORDLIST) as f:
    for line in f:
        word = line.rstrip()

        all_words_lis.append(word)
        all_words_set.add(word)

