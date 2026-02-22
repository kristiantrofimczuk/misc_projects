import pygame, sys
from random import randint
import time


pygame.init()


img_flashlight = pygame.image.load("flashlight.png")

gamemap = ""
with open("christmas_tree.txt", 'r') as f:
  gamemap = f.read().rstrip().split('\n')

  for i, row in enumerate(gamemap):
    gamemap[i] = list(row)

BLOCK_SCALE = 8

####Z
# dynamically create window size based off of the map size

height = len(gamemap)

# window width is the width of the longest line
width = 0
for line in gamemap:
  le = len(line)
  if le > width:
    width = le

width  *= BLOCK_SCALE
height *= BLOCK_SCALE

screen = pygame.display.set_mode((width, height))

start_pos = [0, 0]

for y, row in enumerate(gamemap):
  for x, block in enumerate(row):
    if block == "S":
      start_pos[0] = x * BLOCK_SCALE
      start_pos[1] = y * BLOCK_SCALE

      break

pos = [start_pos[0]+0, start_pos[1]+0]

# "distance" or "texture"
FLASHLIGHT_MODE = "texture"

# only if flashlight mode is "distance"
FLASHLIGHT_RANGE = 50

PLAYER_SCALE = 6
PLAYER_SPEED = 75

delta_time = 1
while True:

  frame_start = time.time()

  player_color = (255, 255, 0)

  for e in pygame.event.get():
    if e.type == pygame.QUIT:
      sys.exit()

  screen.fill((0, 0, 0))

  keys = pygame.key.get_pressed()

  prev = [pos[0]+0, pos[1]+0]

  if keys[pygame.K_w]:
    pos[1] -= PLAYER_SPEED * delta_time
  if keys[pygame.K_s]:
    pos[1] += PLAYER_SPEED * delta_time
  
  if keys[pygame.K_a]:
    pos[0] -= PLAYER_SPEED * delta_time

  if keys[pygame.K_d]:
    pos[0] += PLAYER_SPEED * delta_time

  if keys[pygame.K_BACKSPACE]:
    pos = [start_pos[0]+0, start_pos[1]+0]


  for y, row in enumerate(gamemap):
    for x, block in enumerate(row):

      if block == ' ' or block == 'S': continue

      sx = x * BLOCK_SCALE
      sy = y * BLOCK_SCALE

      # if pos[0] > sx and pos[0] < sx + BLOCK_SCALE:
      #   player_color = (255, 0, 255)

      if pos[0] < sx + BLOCK_SCALE and pos[0] + PLAYER_SCALE > sx:
        
        if pos[1] < sy + BLOCK_SCALE and pos[1] + PLAYER_SCALE > sy:

          if keys[pygame.K_LSHIFT]:
            gamemap[y][x] = ' '
          else:
            pos = [prev[0]+0, prev[1]+0]
          #player_color = (255, 0, 255)

      col = (0, 0, 0)

      if block == "#":
        col = (255, 255, 255)

      if block == "R":
        col = (255, 0, 0)
      if block == "G":
        col = (0, 255, 0)
      if block == "B":
        col = (0, 0, 255)


      dif = (pos[0] - sx, pos[1] - sy)

      if FLASHLIGHT_MODE == "texture" or (FLASHLIGHT_MODE == "distance" and (dif[0]**2 + dif[1]**2)**0.5 < FLASHLIGHT_RANGE):

        pygame.draw.rect(screen, col, pygame.Rect(sx, sy, BLOCK_SCALE, BLOCK_SCALE))

  pygame.draw.rect(screen, player_color, pygame.Rect(pos[0], pos[1], PLAYER_SCALE, PLAYER_SCALE))

  if FLASHLIGHT_MODE == "texture":
    tx_sz = img_flashlight.get_size()

    tx_x = pos[0] - (tx_sz[0] // 2)
    tx_y = pos[1] - (tx_sz[1] // 2)

    # top
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(0, 0, width, tx_y))

    # bottom
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(0, tx_y+tx_sz[1], width, height))

    # left
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(0, tx_y, tx_x, tx_sz[1]))

    # right
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(tx_x+tx_sz[0], tx_y, width, tx_sz[1]))  


    screen.blit(img_flashlight, (tx_x, tx_y), special_flags=pygame.BLEND_RGB_MULT)


  pygame.display.flip()

  delta_time = time.time() - frame_start


