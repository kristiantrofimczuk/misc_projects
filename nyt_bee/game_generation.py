import random
import sys

import words

ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def purely_random():
    letters = []

    already_chosen = set()
    for _ in range(7):
        while (ltr := random.choice(ALPHABET)) in already_chosen: pass
        already_chosen.add(ltr)

        letters.append(ltr)

    return letters


# Generate a game with at least one pangram
def at_least_one_pangram():
    choices = []
    for word in words.all_words_lis:
        word_letter_set = set(word)

        if len(word_letter_set) == 7:
            choices.append(word_letter_set)

    if len(choices) == 0:
        print("at_least_one_pangram: Unable to find a word that can be used as a pangram",
            file=sys.stderr)
        exit()

    return list(random.choice(choices))

