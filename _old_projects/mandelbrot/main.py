
import pygame, sys
import colorsys
import time

pygame.init()

WIDTH = 200
HEIGHT = 200

screen = pygame.display.set_mode((WIDTH, HEIGHT))

SCREENSHOT = False


MANDELBROT_OFFSET_X = 0.0
MANDELBROT_OFFSET_Y = 0.0

#MANDELBROT_OFFSET_X = 0.7833
#MANDELBROT_OFFSET_Y = 0.7833

#
JULIA = False

# filled
#JULIA_X = -0.8406
#JULIA_Y = 0.1242

#JULIA_X = -0.7600
#JULIA_Y = 0.0500

#JULIA_X = -0.8500
#JULIA_Y = 0.2000

#JULIA_X = 0.300
#JULIA_Y = -0.5500

JULIA_X = -1.280
JULIA_Y = 0.0000

# dust
#JULIA_X = 0.2700
#JULIA_Y = 0.0000

#JULIA_X = 0.4000
#JULIA_Y = 0.0000

#JULIA_X = -0.7600
#JULIA_Y = 0.0800
#

BACKGROUND_COL = (180, 210, 235)
SET_COL = (0, 0, 0)

X_SCALE = 0.25
Y_SCALE = 0.25

X_SHIFT = 0.5
Y_SHIFT = 0.5

ITERATIONS = 500000


# whether or not to render the other half in realtime instead of just at the end
SHOULD_RENDER_OTHER_HALF = True



def render_other_half():

  if JULIA:
    screen.blit(
      pygame.transform.rotate(screen, 180),
      (0, Y_SHIFT * HEIGHT),

      # prevent it from destroying the other half
      (0, abs(Y_SHIFT * HEIGHT - HEIGHT +  1), WIDTH, HEIGHT)

    )
  else:
    screen.blit(
                                  # xbool,  ybool
      pygame.transform.flip(screen, False,  True),
      (0, Y_SHIFT * HEIGHT),

      # prevent it from destroying the other half
      (0, abs(Y_SHIFT * HEIGHT - HEIGHT + 1), WIDTH, HEIGHT)
    )


def get_color_at(x, y):
  
  if JULIA:
    c = complex(JULIA_X, JULIA_Y)
    z = complex(x, y)
  
  else:
    c = complex(x, y)
    z = complex(MANDELBROT_OFFSET_X, MANDELBROT_OFFSET_Y)

  color = SET_COL

  previous = set()

  for _iter in range(ITERATIONS):

    if z in previous:
      #color = (255, 255, 255)
      break

    previous.add(z)

    # don't need to square root since it's just checking
    if (z.real * z.real) + (z.imag * z.imag) > 4:

      r, g, b = colorsys.hsv_to_rgb(_iter / 255, 1, 1)

      r *= 255
      g *= 255
      b *= 255

      color = (
        b, g, r
      )

      break

    z = (z * z) + c
    #z = complex(z.imag, z.real)


  return color


screen.fill(BACKGROUND_COL)

for y in range(HEIGHT):

  if y == Y_SHIFT * HEIGHT + 1:
    break

  for x in range(WIDTH):

    _x = (x - (X_SHIFT * WIDTH)) / (WIDTH / (1/X_SCALE))
    _y = (y - (Y_SHIFT * HEIGHT)) / (HEIGHT / (1/Y_SCALE))


    if (_x * _x) + (_y * _y) > 4:
      continue
    else:
      screen.set_at((x, y), get_color_at(_x, _y))


    if SHOULD_RENDER_OTHER_HALF:      
      render_other_half()

    pygame.display.flip()

# need to do it at the end to get the full image
if not SHOULD_RENDER_OTHER_HALF:
  render_other_half()


pygame.display.flip()

print("done")

if SCREENSHOT:
  filename = f"{int(time.time())}.png"

  if JULIA:
    filename = "j_" + filename
  else:
    filename = "m_" + filename

  pygame.image.save(screen, filename)

while True:
  for e in pygame.event.get():
    if e.type == pygame.QUIT:
      sys.exit()
