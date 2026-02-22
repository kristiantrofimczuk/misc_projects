################
# some of the worst code i've ever written
# but it works seemingly perfectly at the moment
#
# it has actually good and responsive movement
# (ignoring replit being a stupid slow chungus)
# unlike almost every other snake implementation
########

import pygame, sys

import time
import random

pygame.init()



WIDTH  = 200
HEIGHT = 200

window_title = "Snake..."


screen = pygame.display.set_mode((WIDTH, HEIGHT))


BG_COLOR = (135, 235, 125)

## lose / win screen stuff

MID_X = WIDTH  // 2
MID_Y = HEIGHT // 2

# move it up a bit
MID_Y -= MID_Y // 3

# ['dejavuserif', 'dejavusansmono', 'freesans', 'dejavusans', 'freeserif', 'freemono']
scorefont = pygame.font.SysFont("dejavusansmono", 12)

# You win! / You suck!
mainfont = pygame.font.SysFont("dejavusansmono", 24)

# retry
retryfont = pygame.font.SysFont("dejavusansmono", 9)
retrystr = "press space"
retrytext = retryfont.render(retrystr, False, (0, 0, 0))
retrytext_o = retryfont.render(retrystr, False, BG_COLOR)



## win screen
winstr = "You win!"
wintext = mainfont.render(winstr, False, (0, 0, 0))
wintext_o = mainfont.render(winstr, False, BG_COLOR)

## fail screen

failstr = "You suck!"
failtext = mainfont.render(failstr, False, (0, 0, 0))
failtext_o = mainfont.render(failstr, False, BG_COLOR)

## images
img_retry = pygame.image.load("retry.png")


img_solid = pygame.image.load("solid.png")
img_plus  = pygame.image.load("plus.png")
img_food  = pygame.image.load("food.png")

img_spider = pygame.image.load("spider.png")
img_star = pygame.image.load("star.png")

img_dead  = pygame.image.load("dead_invert_outline.png")

img_dead_icon = pygame.image.load("dead.png")

# img_white_solid = pygame.Surface((9, 9))
# img_white_solid.fill((255, 255, 255))


#sound_eat = pygame.mixer.Sound("eat.ogg")


# reward for eating food
reward = 1


class Cell:

  image = None

  x = 0
  y = 0

  prev_x = 0
  prev_y = 0

  def __init__(self, x, y, image):

    self.image = image

    self.x = x
    self.y = y

    self.prev_x = x
    self.prev_y = y

  def draw(self):
      screen.blit(self.image, (self.x, self.y))

  def random_pos(self, thesnake):

    did = False

    while True:
      if self in thesnake or not did:
        self.x = random.randint(0, round(WIDTH  // 10) - 1) * 10
        self.y = random.randint(0, round(HEIGHT // 10) - 1) * 10
        #print(self.x, self.y)

        did = True

      else:
        break

    #print(self.x, self.y)

  # allows use of the "in" operator to test for collisions
  def __eq__(self, other):
    return self.x == other.x and self.y == other.y






DIR_UP    = 1
DIR_DOWN  = 2
DIR_LEFT  = 3
DIR_RIGHT = 4



top_secret = {         # kys    chu    spi    kju    dprk
  "kys": lambda:        (True,  False, False, False, False),
  "chungus": lambda:    (False, True,  False, False, False),
  "spiders": lambda:    (False, False, True,  False, False),
  "kimjongun": lambda:  (False, False, False, True,  False),
  "northkorea": lambda: (False, False, False, False, True )
}




def get_dir(key, curdir):
  newdir = curdir+0
  if key == pygame.K_w and curdir != DIR_DOWN:
    newdir = DIR_UP+0

  if key == pygame.K_a and curdir != DIR_RIGHT:
    newdir = DIR_LEFT+0

  if key == pygame.K_s and curdir != DIR_UP:
    newdir = DIR_DOWN+0

  if key == pygame.K_d and curdir != DIR_LEFT:
    newdir = DIR_RIGHT+0

  return newdir


highscore = 0

def Play():

  global highscore
  global img_food

  pygame.display.set_caption(window_title)
  pygame.display.set_icon(img_food)


  # dimension / 2, rounded to 10
  start_x = round((WIDTH  / 2) // 10) * 10
  start_y = round((HEIGHT / 2) // 10) * 10

  snake = [
    Cell(start_x, start_y,   img_solid),
    #Cell(start_x, start_y+10, img_plus),
    #Cell(start_x, start_y+20, img_plus),
    #Cell(start_x, start_y+30, img_plus),
    #Cell(start_x, start_y+40, img_plus),
    #Cell(start_x, start_y+50, img_plus),
  ]


  """
  snake = [
    Cell(0, HEIGHT, img_solid),

  ]

  for i in range((WIDTH // 10) * (HEIGHT // 10)):
    snake.append(Cell(0, HEIGHT, img_plus))
  del i

  print(len(snake))
  """

  food = Cell(0, 0, img_food)

  food.random_pos(snake)


  # lol.
  secret_str = ""

  score = 0

  curkey = pygame.K_w
  queued_keys = []

  curdir = DIR_UP+0

  spiders = False
  spidermove = 0

  tmp_reward = reward+0

  while True:

    failed = False
    #
    killed = False
    #
    won    = False


    for e in pygame.event.get():
      if e.type == pygame.QUIT:
        sys.exit()

      if e.type == pygame.KEYDOWN:

        if e.key == pygame.K_w:
          queued_keys.append(e.key)

        if e.key == pygame.K_a:
          queued_keys.append(e.key)

        if e.key == pygame.K_s:
          queued_keys.append(e.key)

        if e.key == pygame.K_d:
          #if (len(queued_keys) == 0 or queued_keys[-1] != pygame.K_a):
          queued_keys.append(e.key)


        secret_str += e.unicode
        lst = len(secret_str)
        valid = False

        #print(secret_str)

        lts = len(top_secret)
        for i, k in enumerate(top_secret):
          if lst <= len(k) and lst > 0:
            if secret_str[lst-1] != k[lst-1] and not valid:
              if i == lts-1:
                secret_str = e.unicode
                lst = 1
            else:
              valid = True
            if secret_str == k:
              ret = top_secret[k]()

              failed = ret[0]
              killed = ret[0]
              won = ret[1]
              if ret[2]:
                food.image = img_spider
                pygame.display.set_icon(img_spider)
                spiders = True
                if reward == 1:
                  tmp_reward = 2
              if ret[3]:
                tmp_reward = 50
              if ret[4]:
                food.x = -10
                food.y = -10
              secret_str = ""
              lst = 0


    if len(queued_keys) > 0:
      #print(queued_keys)
      curkey = queued_keys[0]
      del queued_keys[0]


    curdir = get_dir(curkey, curdir)


    screen.fill(BG_COLOR)

    if snake[0] == food:

      if tmp_reward > 1:
        for i in range(tmp_reward):
          end_cel = snake[-1]

          snake.append(Cell(end_cel.x, end_cel.y, img_plus))
      else:
        end_cel = snake[-1]

        snake.append(Cell(end_cel.prev_x, end_cel.prev_y, img_plus))


      score += tmp_reward
      if score > highscore:
        highscore = score+0

      pygame.display.set_caption(str(score))

      #sound_eat.play()

      if len(snake) >= (WIDTH / 10) * (HEIGHT / 10):
        won = True
      else:
        food.random_pos(snake)

    if spiders:
      if spidermove % 4 == 0:

        food.prev_x = food.x
        food.prev_y = food.y

        food.x += random.randint(-1, 1) * 10
        food.y += random.randint(-1, 1) * 10

        if food.x < 0 or food.x > WIDTH-10 or food.y < 0 or food.y > HEIGHT-10:
          food.x = food.prev_x
          food.y = food.prev_y

      spidermove += 1
    
    if not won:
      food.draw()


    for ind, cel in enumerate(snake):

      cel.prev_x = cel.x+0
      cel.prev_y = cel.y+0

      if ind == 0:

        # if cel.x > WIDTH-1 or cel.x < 0 or cel.y > HEIGHT-1 or cel.y < 0:
        #   cel.image = img_dead
        #   failed = True

        if curdir == DIR_UP:
          if cel.y == 0:
            failed = True
          else:
            cel.y -= 10
        if curdir == DIR_LEFT:
          if cel.x == 0:
            failed = True
          else:
            cel.x -= 10
        if curdir == DIR_DOWN:
          if cel.y == HEIGHT-10:
            failed = True
          else:
            cel.y += 10
        if curdir == DIR_RIGHT:
          if cel.x == WIDTH-10:
            failed = True
          else:
            cel.x += 10

      else:
        if not failed or killed:
          cel.x = snake[ind-1].prev_x+0
          cel.y = snake[ind-1].prev_y+0

    if snake[0] in snake[1:] and not won:
      failed = True

    if failed and not won:
      snake[0].image = img_dead

    for cel in snake:
      # don't draw the cell the head collided with
      if cel != snake[0] or cel is snake[0]:
        cel.draw()

    pygame.display.flip()

  
    if failed and not won:
      pygame.display.set_caption(failstr)
      pygame.display.set_icon(img_dead_icon)
    
      time.sleep(1)
      break

    if won:
      pygame.display.set_caption(winstr)
      img_food = img_star
      pygame.display.set_icon(img_food)

      time.sleep(1)
      break

    time.sleep(0.1)

  if failed and not won:
    Fail(score)
  if won:
    Win(score)



def wait_for_space():
  while True:

    for e in pygame.event.get():
      if e.type == pygame.QUIT:
        sys.exit()

      if e.type == pygame.KEYDOWN:
        if e.key == pygame.K_SPACE:
          Play()

def blit_outlined_text(textsurf, textsurf_o, pos):
  screen.blit(textsurf_o, (pos[0] - 1, pos[1] - 1))
  screen.blit(textsurf_o, (pos[0] - 1, pos[1] + 1))
  screen.blit(textsurf_o, (pos[0] + 1, pos[1] + 1))
  screen.blit(textsurf_o, (pos[0] + 1, pos[1] - 1))

  screen.blit(textsurf, pos)


def blit_score_text(score, maintext_size):

  # score and high score
  scorestr  = f"score{' '*4}{score}"
  hscorestr = f"highscore{' '*4}{highscore}"

  scoresize = scorefont.size(scorestr.replace(' ', ''))

  scoretext = scorefont.render(scorestr, False, (0, 0, 0))
  scoretext_o = scorefont.render(scorestr, False, BG_COLOR)

  hscoretext = scorefont.render(hscorestr, False, (0, 0, 0))
  hscoretext_o = scorefont.render(hscorestr, False, BG_COLOR)

  TEXT_X = MID_X - scoresize[0] // 2
  TEXT_Y = MID_Y - maintext_size[1]

  blit_outlined_text(scoretext, scoretext_o, (TEXT_X, TEXT_Y))

  TEXT_X = MID_X - scorefont.size(hscorestr)[0] // 2
  TEXT_Y = MID_Y - maintext_size[1] - scoresize[1]

  blit_outlined_text(hscoretext, hscoretext_o, (TEXT_X, TEXT_Y))


def blit_retry_image(score, maintext_size):

  retry_icon_x = MID_X - img_retry.get_width() // 2
  retry_icon_y = MID_Y + maintext_size[1]

  # retry icon
  screen.blit(img_retry, (retry_icon_x, retry_icon_y))

  # press space
  retrysize = retryfont.size(retrystr)

  TEXT_X = MID_X - retrysize[0] // 2
  TEXT_Y = retry_icon_y + img_retry.get_height()

  blit_outlined_text(retrytext, retrytext_o, (TEXT_X, TEXT_Y))


def Win(score):

  winsize = mainfont.size(winstr)

  #screen.fill((
  #  max(0, BG_COLOR[0] - (255 - BG_COLOR[0])),
  #  max(0, BG_COLOR[1] - (255 - BG_COLOR[1])),
  #  max(0, BG_COLOR[2] - (255 - BG_COLOR[2])),
  #))

  TEXT_X = MID_X - winsize[0] // 2
  TEXT_Y = MID_Y - winsize[1] // 2

  # You win!
  blit_outlined_text(wintext, wintext_o, (TEXT_X, TEXT_Y))

  blit_score_text(score, winsize)

  blit_retry_image(score, winsize)

  pygame.display.flip()

  wait_for_space()



def Fail(score):

  failsize = mainfont.size(failstr)

  TEXT_X = MID_X - failsize[0] // 2
  TEXT_Y = MID_Y - failsize[1] // 2

  # You suck!
  blit_outlined_text(failtext, failtext_o, (TEXT_X, TEXT_Y))

  blit_score_text(score, failsize)

  blit_retry_image(score, failsize)

  pygame.display.flip()

  wait_for_space()


Play()
