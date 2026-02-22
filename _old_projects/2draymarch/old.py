
####
# this is an old file because i have to rewrite
# everything 100 times before i'm happy with it
#
# it has a bug where sometimes you just see a dot
# because a circle spawns over the camera
# if this happens just stop and start again
# until it works
#
# press enter in the terminal to generate new
# circles after a render is complete
#
# every fourth render will show the lines of light
####


# 2d raymarching 

import pygame, sys
from math import sin, cos, radians
from random import randint
from time import sleep

pygame.init()

WIDTH = 500
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))

white = (255, 255, 255)
blue = (50, 50, 255)
red = (255, 50, 50)

very_dark_red =  (60, 10, 10)
very_dark_blue = (10, 10, 60)

class v:
  def __init__(self, x, y):
      self.x = x
      self.y = y
  
  def length(self):
      return (self.x**2 + self.y**2) **0.5
      
  def __repr__(self):
      return str(self.x) + ", " + str(self.y)
      
  def normalized(self):
      le = self.length()
      return v(self.x / le, self.y / le)

  # add two vectors' components together
  def vadd(self, other):
      return v(self.x + other.x, self.y + other.y)

  # mul each component by a number
  def mul(self, other):
      return v(self.x * other, self.y * other)

  # step forward by a certain amount
  def step(self, amount):
      n = self.normalized()
      
      n = n.mul(amount)
      
      return self.vadd(n)

  # vector other to vector self
  def fromto(self, other):
    return v(other.x - self.x, other.y - self.y)

  # convert vector to a tuple for pygame ease
  # v(1, 2) -> (1, 2)
  def totuple(self):
    return (self.x, self.y)

  def tointtuple(self):
    return (int(self.x), int(self.y))

  # rotate by angle in degrees
  # modifies self
  def rotate(self, deg):
    
    theta = radians(deg)

    st = sin(theta)
    ct = cos(theta)
    
    mat = [
      [ct, -st],
      [st, ct]
    ]

    newx = (mat[0][0] * self.x) + (mat[0][1] * self.y)

    newy = (mat[1][0] * self.x) + (mat[1][1] * self.y)

    self.x = newx
    self.y = newy

  # draw this vector.
  # base is the tail point from where the vector should be drawn
  # if base is not provided, it defaults to the origin
  def draw(self, col=None, base=None):
    if base is None:
      base = v(0, 0)

    if col is None:
      col = blue

    pygame.draw.line(screen, col, base.totuple(), base.vadd(self).totuple())

  def copy(self):
    return v(self.x+0, self.y+0)

class circle:
  def __init__(self, pos, radius):
    self.pos = pos
    self.radius = radius

  # signed distance function for a circle
  def sdist(self, camera, point):
    return point.fromto( cam.fromto(self.pos) ).length() - self.radius

  def draw(self, color, thick):
    pygame.draw.circle(screen, color, self.pos.totuple(), self.radius, thick)


# the camera position
cam = v(WIDTH // 2, HEIGHT // 2)
#cam = v(100, 100)


# all objects in the scene
"""
scene = [
  circle(v(50, 50), 30),
  circle(v(450, 450), 30),
  circle(v(450, 50), 100),
  circle(v(50, 450), 100),
  

]
"""

scene = []

def generate_circle():
    newcircle = circle(
      v(randint(0, WIDTH), randint(0, HEIGHT)),
      randint(10, 150)
    )
    return newcircle
def generate_scene():
  for i in range(randint(1, 10)):
    newcircle = generate_circle()

    while newcircle.sdist(v(0, 0), cam) < 1:
      newcircle = generate_circle()

    scene.append(newcircle)

generate_scene()

def closest_sceneobj(point):
  lowest = None
  closest = None

  for sceneobj in scene:
    if lowest is None:
      lowest = sceneobj.sdist(cam, point)
    else:
      sdist = sceneobj.sdist(cam, point)
      if sdist < lowest:
        lowest = sdist
        closest = sceneobj

  return closest, lowest

# angle resolution
detail = 5

def deg_to_rgb(deg):
  scaled = (255 / (360 * detail) ) * deg

  r = scaled
  g = 255-scaled
  b = 255

  return (int(r), int(g), int(b))

# control if it should show the light beam
iterations = 0
while True:
  for e in pygame.event.get():
    if e.type == pygame.QUIT:
      sys.exit()

  screen.fill((0, 0, 0))

  #for sceneobj in scene:
    #sceneobj.draw()

  # the direction the camera is looking
  lookdir = v(1, 0)

  for deg in range(360 * detail):
    lookdir.rotate(1 / detail)

    looksteps = lookdir.copy()

    showlight = iterations % 4 == 0

    while True:

      sceneobj, sdist = closest_sceneobj(looksteps)


      # too far, prevent infinite loops
      if sdist > 1000000:
        if showlight:
          looksteps.draw(very_dark_red, cam)
        break

      # collision
      if sdist < 0.0001:

        if showlight:
          looksteps.draw(very_dark_blue, cam)

        screen.set_at(cam.vadd(looksteps).tointtuple(), deg_to_rgb(deg))

        pygame.display.flip()
        #circle(cam.vadd(looksteps), 4).draw(deg_to_rgb(deg), 4)
        break

      looksteps = looksteps.step(sdist)

  pygame.display.flip()

  """
  for sceneobj in scene:
    sceneobj.draw(white, 1)

  pygame.display.flip()
  """

  input()
  generate_scene()

  iterations += 1
