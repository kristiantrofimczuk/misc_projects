import hashlib
from urllib.parse import quote_plus
import sys

MINI = 1
BEE = 2
QUIZ = 3

# False = spaces
# True = index
HEXAGON = (
    ((False, 4), (True, 3)),
    ((True, 2), (False, 7), (True, 4)),
    ((False, 4), (True, 1)),
    ((True, 7), (False, 7), (True, 5)),
    ((False, 4), (True, 6))
)


def url_mini(date, time):
    base = "https://www.nytimes.com/badges/games/mini.html"

    params = f"d={date}&t={time}"
    md5 = hashlib.md5(params.encode()).hexdigest()

    params_urlencoded = f"d={quote_plus(date)}&t={quote_plus(time)}"
    return f"{base}?{params_urlencoded}&c={md5}&smid=url-share"

def url_bee(date, letters, points, rank):
    base = "https://www.nytimes.com/badges/games/v1/bee.html"
    
    params = f"d={date}&l={letters}&p={points}&r={rank}"
    md5 = hashlib.md5(params.encode()).hexdigest()

    params_urlencoded = f"d={quote_plus(date)}&l={quote_plus(letters)}&p={quote_plus(points)}&r={quote_plus(rank)}"
    return f"{base}?{params_urlencoded}&c={md5}&smid=url-share"

def url_quiz(date, questions, score):
    base = "https://www.nytimes.com/badges/games/v1/quiz.html"

    #params = f"d={date}&m={questions}&s={score}.00"
    params = f"d={date}&m={questions}&s={score}"
    md5 = hashlib.md5(params.encode()).hexdigest()

    #params_urlencoded = f"d={quote_plus(date)}&m={quote_plus(questions)}&s={quote_plus(score)}.00"
    params_urlencoded = f"d={quote_plus(date)}&m={quote_plus(questions)}&s={quote_plus(score)}"
    return f"{base}?{params_urlencoded}&c={md5}&smid=url-share"

try:
    if "mini".startswith(sys.argv[1].lower()):
        game = MINI
    if "bee".startswith(sys.argv[1].lower()):
        game = BEE
    if "quiz".startswith(sys.argv[1].lower()):
        game = QUIZ
except IndexError:
    while True:
        game_answer = input("Which game? mini | bee | quiz\n> ")
        if "mini".startswith(game_answer.lower()):
            game = MINI
            break
        if "bee".startswith(game_answer.lower()):
            game = BEE
            break
        if "quiz".startswith(game_answer.lower()):
            game = QUIZ
            break


if game == MINI:
    required_inputs = ["date", "time"]
if game == BEE:
    required_inputs = ["date", "letters", "points", "rank"]
if game == QUIZ:
    required_inputs = ["date", "questions", "count"]


inputs = []
for i in range(len(required_inputs)):
    try:
        inputs.append(sys.argv[2 + i])
        required_inputs.pop(0)
    except IndexError: break


if game == BEE and "letters" in required_inputs:
    for line in HEXAGON:
        s = ""
        for data in line:
            if data[0]:
                s += str(data[1])
            else:
                s += " " * data[1]
        print(s)
    print("Valid ranks are: Beginner, Good start, Moving up, Good, Solid, Nice, Great, Amazing, Genius, Queen Bee\n")

for inp in required_inputs:
    inputs.append(input(f"Enter a value for {inp}\n> "))


if game == MINI:
    print(url_mini(*inputs))
if game == BEE:
    print(url_bee(*inputs))


    letters = inputs[1]
    for line in HEXAGON:
        s = ""
        for data in line:
            if data[0]:
                try:
                    s += letters[data[1] - 1]
                except IndexError:
                    s += " "
            else:
                s += " " * data[1]
        print(s)

    print(letters[7:])

if game == QUIZ:
    print(url_quiz(*inputs))

