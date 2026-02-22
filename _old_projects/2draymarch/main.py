import pygame, sys, time

from math import sin
from random import randint

import vector
import colors
import shapes
import camera

pygame.init()

WIDTH = 500
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))

def pre_keybinds(cam):
  for e in events:
    if e.type == pygame.QUIT:
      sys.exit()

    if e.type == pygame.KEYUP:
      if e.key == pygame.K_n:
        cam.quit_render()

def post_keybinds():
  for e in events:
    if e.type == pygame.KEYUP:
      if e.key == pygame.K_s:
        pygame.image.save(screen, f"screenshots/{int(time.time())}.png")

scene = [
  shapes.Circle(vector.Vector(50, 50), 10),
  shapes.Circle(vector.Vector(450, 50), 100),
  shapes.Circle(vector.Vector(50, 450), 50),

  shapes.Circle(vector.Vector(330, 190), 30),

  shapes.Circle(vector.Vector(380, 380), 50),
  
  shapes.Box(vector.Vector(50, 200), vector.Vector(50, 100), 10),

  shapes.Box(vector.Vector(390, 200), vector.Vector(50, 50), 10),
  shapes.Box(vector.Vector(440, 200), vector.Vector(50, 150), 10)
]

thecam = camera.Camera(WIDTH // 2, HEIGHT // 2)
thecam.set_detail(4)

# the maximum possible distance within the window is from corner to corner
thecam.set_max_distance(vector.Vector(WIDTH, HEIGHT).length())

events = ()

def pre(cam, surface, deg):
  # prevent post_keybinds from consuming the events before pre_keybinds can use them
  global events
  events = tuple(pygame.event.get())
  
  pre_keybinds(cam)

  surface.fill(colors.black)

  for shape in scene:
    shape.draw(surface, colors.red, 1)

  #time.sleep(1)

thecam.add_hook("Pre", pre)

def post_ray_step(cam, surface, deg, raypoint, shape, sdist):
  # draw those massive circles that you see in every raymarching visualisation
  shapes.Circle(cam.pos + raypoint, abs(sdist)).draw(surface, colors.blue, 3)

  # draw the ray itself, with the tail set at the camera pos
  raypoint.draw(surface, colors.white, cam.pos)

  # draw a circle at each step
  shapes.Circle(cam.pos + raypoint, 3).draw(surface, colors.green, 3)

thecam.add_hook("PostRayStep", post_ray_step)

def onhit(cam, surface, deg, raypoint, shape, sdist):

  # keep a history of hit points so they can be drawn during the "Post" hook
  hits.append((raypoint, deg))

thecam.add_hook("OnHit", onhit)

def post(cam, surface, deg, raypoint, shape, sdist):

  # draw the closest shape to the very last raypoint
  shape.draw(surface, colors.green, 1)

  # draw every hit, with the color changing depending on the angle the camera was at when the hit happened
  for pos in hits:
    shapes.Circle((cam.pos + pos[0]), 3).draw(surface, colors.deg_to_rgb(cam.detail, pos[1]), 3)

  # if this camera uses a different surface, make sure it ends up on the screen
  screen.blit(surface, (0, 0))

  pygame.display.flip()

  post_keybinds()

thecam.add_hook("Post", post)

while True:
  hits = []
  thecam.render(screen, scene)

  pos = vector.Vector(randint(0, WIDTH), randint(0, HEIGHT))
  thecam.set_pos(pos)
