import pygame, sys, time


#uhGUYAGHUOIFjouhfUHWnkLWAK OUYouhgnjkl;bdijhgnjkm <>Q?R
pygame.init()

WIDTH = 700
HEIGHT = 550

screen = pygame.display.set_mode((WIDTH, HEIGHT))

BG_COLOR = (180, 230, 240)
DARK_COLOR = (230, 190, 5)
ANT_COLOR = (255, 60, 0)

STEP = 5

DARK  = 1

DIR_LEFT = 0
DIR_RIGHT = 1
DIR_UP = 2
DIR_DOWN = 3

_dir = None
_map = {}



#ant = (WIDTH // 2 // 2, HEIGHT // 2 + (HEIGHT // 2 // 2))
ant = (WIDTH // 2 // 1.5, HEIGHT // 2)




def turn_left(curdir):
  return {
    DIR_LEFT: DIR_DOWN,
    DIR_RIGHT: DIR_UP,
    DIR_UP: DIR_LEFT,
    DIR_DOWN: DIR_RIGHT
  }[curdir]

def turn_right(curdir):
  return {
    DIR_LEFT: DIR_UP,
    DIR_RIGHT: DIR_DOWN,
    DIR_UP: DIR_RIGHT,
    DIR_DOWN: DIR_LEFT
  }[curdir]

while True:

  for e in pygame.event.get():
    if e.type == pygame.QUIT:
      sys.exit()

  screen.fill(BG_COLOR)

  for pos in _map.keys():

      pygame.draw.rect(screen, DARK_COLOR, pygame.Rect(pos[0], pos[1], STEP-1, STEP-1))

  pygame.draw.rect(screen, ANT_COLOR, pygame.Rect(ant[0], ant[1], STEP-1, STEP-1))
  
  oncel = _map.get(ant, None)

  # change direction
  if _dir is None:

    if oncel is None:
      _dir = DIR_UP
    else:
      _dir = DIR_DOWN
  else:

    if oncel is None:
      _dir = turn_right(_dir)
    else:
      _dir = turn_left(_dir)
  
  # change current cel
  if oncel is None:
    _map[ant] = DARK
  else:
    del _map[ant]    


  # move using direction
  if _dir == DIR_LEFT:
    ant = (ant[0] - STEP, ant[1])
  if _dir == DIR_RIGHT:
    ant = (ant[0] + STEP, ant[1])

  if _dir == DIR_UP:
    ant = (ant[0], ant[1] - STEP)
  if _dir == DIR_DOWN:
    ant = (ant[0], ant[1] + STEP)


  pygame.display.flip()
  #time.sleep(1)

