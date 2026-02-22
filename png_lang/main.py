import functools
import hashlib
import sys
import time
import random

import pygame
import pygame.gfxdraw

pygame.init()

#program = pygame.image.load(sys.argv[1]).convert()
program = pygame.image.load(sys.argv[1])

WIDTH  = program.get_width ()
HEIGHT = program.get_height()

assert WIDTH  % 16 == 0
assert HEIGHT % 16 == 0

screen = pygame.display.set_mode( (WIDTH, HEIGHT) )

GRID_WIDTH  = WIDTH  // 16
GRID_HEIGHT = HEIGHT // 16

grid = [None] * GRID_WIDTH * GRID_HEIGHT

# 16x6
character_atlas = pygame.image.load("arial_bold.png").convert()

characters = []
for x in range(16):
    for y in range(6):
        if (x, y) == (15, 5): break

        rect = pygame.Rect(x * 16, y * 16, 16, 16)
        char_img = character_atlas.subsurface(rect)
        

        lookup = """ !"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"""

        characters.append( (lookup[y * 16  + x], char_img) )


start_up    = pygame.image.load("icons/start_up.png").convert()
start_down  = pygame.image.load("icons/start_down.png").convert()
start_left  = pygame.image.load("icons/start_left.png").convert()
start_right = pygame.image.load("icons/start_right.png").convert()

conditional = pygame.image.load("icons/conditional.png").convert()

up    = pygame.image.load("icons/up.png").convert()
down  = pygame.image.load("icons/down.png").convert()
left  = pygame.image.load("icons/left.png").convert()
right = pygame.image.load("icons/right.png").convert()

swap = pygame.image.load("icons/swap.png").convert()
dup = pygame.image.load("icons/dup.png").convert()
double = pygame.image.load("icons/double.png").convert()
inc = pygame.image.load("icons/inc.png").convert()
dec = pygame.image.load("icons/dec.png").convert()
add = pygame.image.load("icons/add.png").convert()
sub = pygame.image.load("icons/sub.png").convert()
mul = pygame.image.load("icons/mul.png").convert()
div = pygame.image.load("icons/div.png").convert()

min_ = pygame.image.load("icons/min.png").convert()
max_ = pygame.image.load("icons/max.png").convert()

ind = pygame.image.load("icons/ind.png").convert()
not_ = pygame.image.load("icons/not.png").convert()
bitwise_negate = pygame.image.load("icons/bitwise_negate.png").convert()

new  = pygame.image.load("icons/new.png").convert()
set_ = pygame.image.load("icons/set.png").convert()
get  = pygame.image.load("icons/get.png").convert()

out  = pygame.image.load("icons/out.png").convert()

START_UP = 1
START_DOWN = 2
START_LEFT = 3
START_RIGHT = 4

CONDITIONAL = 5

UP = 6
DOWN = 7
LEFT = 8
RIGHT = 9

SWAP = 10
DUP = 11
DOUBLE = 12
INC = 13
DEC = 14
ADD = 15
SUB = 16
MUL = 17
DIV = 18

MIN = 19
MAX = 20

IND = 21
NOT = 22
BITWISE_NEGATE = 23

NEW = 24
SET = 25
GET = 26

OUT = 27




# compares a user-drawn cell to a builtin icon
def compare_cell_to_icon(cell, icon):
    for i in range(16*16):
        x = i % 16
        y = i // 16

        cell_pix = cell.get_at( (x, y) )
        icon_pix = icon.get_at( (x, y) )
        
        if cell_pix != icon_pix: return False
    return True

def compare_cell_to_character(cell, char_img):
    digit_character  = False
    string_character = False

    for i in range(16*16):
        x = i % 16
        y = i // 16

        cell_pix = cell    .get_at( (x, y) )
        char_pix = char_img.get_at( (x, y) )

        if char_pix == pygame.Color("black"):

            if cell_pix == pygame.Color("white"):
                # ensure that the background is either black or white, no multicolor
                if string_character: return {"matches": False}
                digit_character = True
                continue

            if cell_pix == pygame.Color("black"):
                # same thing here
                if digit_character: return {"matches": False}
                string_character = True
                continue

            # if the pixel wasn't black or white
            return {"matches": False}

        elif cell_pix == pygame.Color("white"):
                if digit_character: return {"matches": False}
                string_character = True

        elif cell_pix == pygame.Color("black"):
                if string_character: return {"matches": False}
                digit_character = True

        else: return {"matches": False}


    return {"matches": True, "digit_character": digit_character, "string_character": string_character}

            
    

def hash_cell(cell):
    sha256 = hashlib.sha256()

    for x in range(16):
        for y in range(16):
            pix = cell.get_at( (x, y) )

            sha256.update( pix.r.to_bytes() )
            sha256.update( pix.g.to_bytes() )
            sha256.update( pix.b.to_bytes() )
            sha256.update( pix.a.to_bytes() )

    return sha256.digest()


start_cell = None

TYPE_ICON = 1
TYPE_CHARACTER = 2
TYPE_OTHER = 3

# A semitransparent square
cursor = pygame.Surface( (16, 16) )
cursor.set_alpha(127)
cursor.fill( (0, 0, 0) )

for x in range(GRID_WIDTH):
    for y in range(GRID_HEIGHT):
        #screen.blit(program, (0, 0))
        #screen.blit(cursor, (x * 16, y * 16))

        #pygame.display.flip()


        #last_iteration = x == GRID_WIDTH-1 and y == GRID_HEIGHT-1

        rect = pygame.Rect(x * 16, y * 16, 16, 16)
        cell = program.subsurface(rect)


        cell_hash = hash_cell(cell)

        if compare_cell_to_icon(cell, start_up):
            # it's invalid for a program to have multiple of them
            #
            # but maybe it would be cool if the interpreter just chose a random starting point in that case?
            assert not start_cell

            start_cell = {"pos": [x, y], "dir": [0, -1]}
            grid[y * GRID_WIDTH + x] = {"type": TYPE_ICON,"value": START_UP, "cell_hash": cell_hash}
            continue

        if compare_cell_to_icon(cell, start_down):
            assert not start_cell

            start_cell = {"pos": [x, y], "dir": [0, 1]}
            grid[y * GRID_WIDTH + x] = {"type": TYPE_ICON,"value": START_DOWN, "cell_hash": cell_hash}
            continue

        if compare_cell_to_icon(cell, start_left):
            assert not start_cell

            start_cell = {"pos": [x, y], "dir": [-1, 0]}
            grid[y * GRID_WIDTH + x] = {"type": TYPE_ICON,"value": START_LEFT, "cell_hash": cell_hash}
            continue

        if compare_cell_to_icon(cell, start_right):
            assert not start_cell

            start_cell = {"pos": [x, y], "dir": [1, 0]}
            grid[y * GRID_WIDTH + x] = {"type": TYPE_ICON,"value": START_RIGHT, "cell_hash": cell_hash}
            continue

        comparisons = list(map(
                functools.partial(compare_cell_to_icon, cell),
                [conditional, up, down, left, right, swap, dup, double, inc, dec, add, sub, mul, div, min_, max_, ind, not_, bitwise_negate, new, set_, get, out]
        ))

        if any(comparisons):
            icon = [CONDITIONAL, UP, DOWN, LEFT, RIGHT, SWAP, DUP, DOUBLE, INC, DEC, ADD, SUB, MUL, DIV, MIN, MAX, IND, NOT, BITWISE_NEGATE, NEW, SET, GET, OUT] \
                    [comparisons.index(True)]

            grid[y * GRID_WIDTH + x] = {"type": TYPE_ICON, "value": icon, "cell_hash": cell_hash}
            continue


        is_other = True
        for character, char_img in characters:
            comparison = compare_cell_to_character(cell, char_img)

            if not comparison["matches"]: continue

            if comparison["digit_character"]:
                assert character in "0123456789"

            grid[y * GRID_WIDTH + x] = {
                    "type": TYPE_CHARACTER,
                    "value": {"character": character, "digit_character": comparison["digit_character"], "string_character": comparison["string_character"]},
                    "cell_hash": cell_hash
            }
            is_other = False


        if is_other: grid[y * GRID_WIDTH + x] = {"type": TYPE_OTHER, "cell_hash": cell_hash}


assert start_cell

value_stack = []
name_stack = []
variables = {}



adding_new_variable = False



# either None or an integer
adding_number = None



pos = start_cell["pos"]
vel = start_cell["dir"]
while True:
    skip = False
    for e in pygame.event.get():
        if e.type == pygame.QUIT: exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE: exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE: skip = False
        if e.type == pygame.MOUSEBUTTONDOWN: skip = False
    if skip: continue

    if not random.randint(0,3):
        screen.blit(program, (0, 0))
        screen.blit(cursor, (pos[0] * 16, pos[1] * 16))
        pygame.display.flip()

    #print(value_stack)

    #time.sleep(1)

    pos[0] += vel[0]
    pos[1] += vel[1]

    cell = grid[pos[1] * GRID_WIDTH + pos[0]]

    #print("="*15)
    #print("-"*15)
    #print("STACK: ", value_stack)
    #print(pos, cell)
    #print("-"*15)
    #print("="*15)
    #print()
    #print()


    


    #############
    # Variables #
    #############

    if adding_new_variable:
        # Only TYPE_OTHER cells can be added as vars
        assert cell["type"] == TYPE_OTHER

        adding_new_variable = False
        variables[cell["cell_hash"]] = None

        continue

    # This will only execute if the cell is TYPE_OTHER, because of the assertion earlier
    if cell["cell_hash"] in variables:
        name_stack.append(cell["cell_hash"])
        continue






    #######################
    # Strings and numbers #
    #######################

    digit_character = False
    string_character = False

    if cell["type"] == TYPE_CHARACTER:
        info = cell["value"]

        if info["digit_character"]:
            digit_character = True

            n = int(info["character"])

            if adding_number is None:
                adding_number = n
            else:
                adding_number *= 10
                adding_number += n

            continue


        if info["string_character"]:
            string_character = True

    if not digit_character and adding_number is not None:
        value_stack.append(adding_number)
        adding_number = None

    if string_character:
            value_stack.append( ord(info["character"]) )





    # If the cell is TYPE_OTHER, but:
    #   - we're not adding it as a var
    #   - it's not already a var
    #   - it's not a character
    # then ignore this cell

    if cell["type"] == TYPE_OTHER: continue



    #############
    # TYPE_ICON #
    #############


    icon = cell["value"]

    if icon == CONDITIONAL:
        #a = value_stack.pop() if pop_mode else value_stack[-1]
        a = value_stack.pop()

        if not a:
            pos[0] += vel[0]
            pos[1] += vel[1]
        continue
    
    if icon == UP:
        vel = [0, -1]
    if icon == DOWN:
        vel = [0, 1]
    if icon == LEFT:
        vel = [-1, 0]
    if icon == RIGHT:
        vel = [1, 0]

    if icon == SWAP:
        value_stack[-1], value_stack[-2] = value_stack[-2], value_stack[-1]

    if icon == DUP:
        value_stack.append(value_stack[-1])

    if icon == DOUBLE:
        value_stack[-1] *= 2

    if icon == INC:
        value_stack[-1] += 1

    if icon == DEC:
        value_stack[-1] -= 1


    if icon == ADD:
        a = value_stack.pop()
        b = value_stack.pop()

        value_stack.append(a + b)
    if icon == SUB:
        a = value_stack.pop()
        b = value_stack.pop()

        value_stack.append(b - a)
    if icon == MUL:
        a = value_stack.pop()
        b = value_stack.pop()

        value_stack.append(a * b)
    if icon == DIV:
        a = value_stack.pop()
        b = value_stack.pop()

        value_stack.append(b / a)


    if icon == MIN:
        value_stack.append(min(value_stack.pop(), value_stack.pop()))

    if icon == MAX:
        value_stack.append(max(value_stack.pop(), value_stack.pop()))


    if icon == IND:
        #a = value_stack.pop() if pop_mode else value_stack[-1]
        a = value_stack.pop()

        value_stack.append(value_stack[a])

    if icon == NOT:
        value_stack[-1] = 0 if value_stack[-1] else 1

    if icon == BITWISE_NEGATE:
        value_stack[-1] = ~value_stack[-1]


    if icon == NEW:
        adding_new_variable = True

    if icon == SET:
        #variables[name_stack.pop()] = value_stack[-1]
        variables[name_stack.pop()] = value_stack.pop()
    if icon == GET:
        val = variables[name_stack.pop()]
        
        assert val is not None
        value_stack.append(val)


    if icon == OUT:
        start_ind = value_stack.pop()

        string = value_stack[start_ind:]
        assert 0 in string

        string = string[:string.index(0)]

        byte_arr = bytearray(string)

        print(byte_arr.decode(), end="", flush=True)










