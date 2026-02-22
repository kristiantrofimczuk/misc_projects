import time
import random
import readline

import words
import settings


# False = spaces
# True = index
HEXAGON = (
    ((False, 4), (True, 2)),
    ((True, 1), (False, 7), (True, 3)),
    ((False, 4), (True, 0)),
    ((True, 6), (False, 7), (True, 4)),
    ((False, 4), (True, 5))
)

def clear():
    print("\033[H\033[J", end="")

def press_enter():
    input("Press Enter to continue\n")

def print_word_list(lis):
    for word in lis:
        if word in pangram_set:
            print(f"{word} (pangram)")
            continue
        print(word)

def handle_command(cmd):
    if cmd == "help":
        print(
            ".shuffle | .s - shuffle letters visually\n"
            ".caps         - toggle uppercase on the letters in the hexagon\n"
            ".found        - show which words you've found\n"
            #".share        - share your score\n"
            ".reveal       - reveal the answers\n"
            ".quit | .q    - quit the game"
        )
        press_enter()

    if cmd in ("shuffle", "s"):
        non_center = letters[1:]
        random.shuffle(non_center)
        letters[1:] = non_center

    if cmd == "caps":
        settings.HEXAGON_UPPERCASE = not settings.HEXAGON_UPPERCASE

    if cmd == "found":
        print_word_list(found_words)
        press_enter()

    #if cmd == "share":
    #    pass

    if cmd == "reveal":
        print_word_list(formable_words)
        press_enter()

    if cmd in ("quit", "q"):
        exit()


letters = settings.GEN(*settings.GEN_ARGS)


formable_words = []
pangram_set = set()
total_formable_words = 0
total_pangrams = 0
max_points = 0

for word in words.all_words_lis:
    info = words.word_info(word, letters)

    if info["formable"]:
        total_formable_words += 1
        formable_words.append(word)

        if len(word) == settings.MIN_WORD_LENGTH:
            max_points += 1
        else:
            max_points += len(word)

        if info["pangram"]:
            total_pangrams += 1
            max_points += 7

            pangram_set.add(word)


found_words = []

points = 0

formable_words_found = 0
pangrams_found = 0
while True:
    clear()


    ranks = (("Beginner", 0), ("Good start", 2), ("Moving up", 5), ("Good", 8), ("Solid", 15), ("Nice", 25), ("Great", 40), ("Amazing", 50), ("Genius", 70), ("Queen Bee", 100))

    for name, percent in ranks:
        if points >= round(max_points * percent / 100):
            rank = name


    print("Type .help for a list of commands")
    print()

    # Statistics
    print(f"{formable_words_found} / {total_formable_words} words found")
    print(f"{pangrams_found} / {total_pangrams} pangrams found")
    print(f"{points} / {max_points} points ({rank})")
    print()

    # Hexagon graphic
    for line in HEXAGON:
        s = ""
        for data in line:
            if data[0]:
                ltr = letters[data[1]]
                s += ltr.upper() if settings.HEXAGON_UPPERCASE else ltr
            else:
                s += " " * data[1]
        print(s)
    print()

    word = input("> ").lower()
    
    if word.startswith("."):
        handle_command(word[1:])
        continue

    info = words.word_info(word, letters)

    errors = []
    if word in found_words: 
        errors.append("Already found")
    if not info["formable"]:
        if not info["is_a_word"]:
            errors.append("Not in word list")
        if not info["good_letters"]:
            errors.append("Bad letters")
        if not info["has_center_letter"]:
            errors.append("Missing center letter")
        if not info["long_enough"]:
            errors.append("Too short")
    
    if errors:
        print("Bad answer!")
        for err in errors:
            print(f"- {err}")

        time.sleep(settings.MESSAGE_TIME_SECONDS)
        continue


    formable_words_found += 1
    found_words.append(word)

    if len(word) == settings.MIN_WORD_LENGTH:
        points += 1
    else: 
        points += len(word)

    if info["pangram"]:
        pangrams_found += 1
        points += 7

        print("Pangram!")
        time.sleep(settings.MESSAGE_TIME_SECONDS)

