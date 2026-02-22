import functools
import hashlib

import pygame

pygame.init()

start_up    = pygame.image.load("start_up.png")
start_down  = pygame.image.load("start_down.png")
start_left  = pygame.image.load("start_left.png")
start_right = pygame.image.load("start_right.png")

conditional = pygame.image.load("conditional.png")

up    = pygame.image.load("up.png")
down  = pygame.image.load("down.png")
left  = pygame.image.load("left.png")
right = pygame.image.load("right.png")

swap = pygame.image.load("swap.png")
double = pygame.image.load("double.png")
add = pygame.image.load("add.png")
sub = pygame.image.load("sub.png")
mul = pygame.image.load("mul.png")
div = pygame.image.load("div.png")
ind = pygame.image.load("ind.png")
not = pygame.image.load("not.png")
bitwise_negate = pygame.image.load("bitwise_negate.png")




new  = pygame.image.load("new.png")
set_ = pygame.image.load("set.png")
get  = pygame.image.load("get.png")

out  = pygame.image.load("out.png")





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
DOUBLE = 11
ADD = 12
SUB = 13
MUL = 14
DIV = 15
IND = 16
NOT = 17
BITWISE_NEGATE = 18

NEW = 19
SET = 20
GET = 21

program = pygame.image.load(sys.argv[1])

assert program.get_width () % 16 == 0
assert program.get_height() % 16 == 0


grid_width  = program.get_width () / 16
grid_height = program.get_height() / 16

grid = [None] * grid_width * grid_height

def lerp(a, b, t):
    return a + t * (b - a)

# compares a user-drawn cell to a builtin icon
def compare_cell_to_icon(cell, icon):
    for x in range(16):
        for y in range(16):
            cell_pix = cell.get_at( (x, y) )
            icon_pix = icon.get_at( (x, y) )

            # no requirements for the color of cell_pix if the alpha of icon_pix is 0
            if icon_pix.a == 0: continue

            # the only time the alpha of cell_pix can be <255 is when the alpha of icon_pix is 0
            if cell_pix.a < 255: return False



            # if the alpha is 255 then it must be identical
            if icon_pix.a == 255:
                if cell_pix.r != icon_pix.r: return False
                if cell_pix.g != icon_pix.g: return False
                if cell_pix.b != icon_pix.b: return False
            

            # if it's somewhere inbetween then it must be possible

            cpr = cell_pix.r / 255
            cpg = cell_pix.g / 255
            cpb = cell_pix.b / 255

            ipr = icon_pix.r / 255 
            ipg = icon_pix.g / 255
            ipb = icon_pix.b / 255
            ipa = icon_pix.a / 255
            
            red_under   = (cpr - ipa * ipr) / (1 - ipa)
            green_under = (cpg - ipa * ipg) / (1 - ipa)
            blue_under  = (cpb - ipa * ipb) / (1 - ipa)

            for channel in (red_under, green_under, blue_under):
                if channel < 0 or channel > 1: return False
    return True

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

for x in range(grid_width):
    for y in range(grid_height):
        last_iteration = x == grid_width-1 and y == grid_height-1

        cell_rect = pygame.Rect(x * 16, y * 16, 16, 16)
        cell = program.subsurface(cell_rect)


        if compare_cell_to_icon(cell, start_up):
            # it's invalid for a program to have multiple of them
            #
            # but maybe it would be cool if the interpreter just chose a random starting point in that case?
            assert not start_cell

            start_cell = {"pos": (x, y), "dir": (0, 1)}
            grid[y * grid_width + x] = START_UP

        if compare_cell_to_icon(cell, start_down):
            assert not start_cell

            start_cell = {"pos": (x, y), "dir": (0, -1)}
            grid[y * grid_width + x] = START_DOWN

        if compare_cell_to_icon(cell, start_left):
            assert not start_cell

            start_cell = {"pos": (x, y), "dir": (-1, 0)}
            grid[y * grid_width + x] = START_LEFT

        if compare_cell_to_icon(cell, start_right):
            assert not start_cell

            start_cell = {"pos": (x, y), "dir": (1, 0)}
            grid[y * grid_width + x] = START_RIGHT

        comparisons = map(
                functools.partial(compare_cell_to_icon, cell),
                [conditional, up, down, left, right, swap, double, add, sub, mul, div, ind, not, bitwise_negate, new, set_, get, out]
        )

        if any(comparisons):
            grid[y * grid_width + x] = \
                    [CONDITIONAL, UP, DOWN, LEFT, RIGHT, SWAP, DOUBLE, ADD, SUB, MUL, DIV, IND, NOT, BITWISE_NEGATE, NEW, SET, GET, OUT][comparisons.index(True)]
            continue


        # if it doesn't match any icons, then store the data itself
        grid[y * grid_width + x] = hash_cell(cell)


assert start_cell

value_stack = []
name_stack = []




pos = start_cell["pos"]
vel = start_cell["dir"]
while True:
    pos[0] += vel[0]
    pos[1] += vel[1]



