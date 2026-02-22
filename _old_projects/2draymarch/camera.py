import vector
import common

from time import sleep

class Camera:
  def __init__(self, x, y):
    self.pos = vector.Vector(x, y)
    #self.lookdir = vector.Vector(0.0001, 0)
    self.reset_lookdir()

    self.detail = 1

    self.max_distance = 10000

    self.should_quit_render = False

    # gmod lua inspired hook system
    # probably totally unnecessary
    self.hooks = {
      "Pre"         : common.empty,
      "OnEscape"    : common.empty,
      "OnHit"       : common.empty,
      "PreRayStep"  : common.empty,
      "PostRayStep" : common.empty,
      "Post"        : common.empty
    }

  def render(self, surface, scene):
    for deg in range( int(360 * self.detail) ):

      self.call_hook("Pre", self, surface, deg)
      
      if self.should_quit_render:
        self.reset_lookdir()
        self.should_quit_render = False
        return

      self.lookdir.rotate(1 / self.detail)

      raypoint = self.lookdir.copy()

      while True:

        self.call_hook("PreRayStep", self, surface, deg, raypoint)

        shape, sdist = self.get_closest_shape(scene, raypoint)

        if sdist > self.max_distance:
          self.call_hook("OnEscape", self, surface, deg, raypoint, shape, sdist)
          break

        # collision       # make sure it's not inside the shape
        if sdist < 0.0001 and sdist > -0.0001:
          self.call_hook("OnHit", self, surface, deg, raypoint, shape, sdist)
          break

        self.call_hook("PostRayStep", self, surface, deg, raypoint, shape, sdist)

        # if it's inside the shape then the sdist will be negative, since stepping forward by a negative value actually moves it backwards, it must be made positive
        raypoint.step(abs(sdist))

      self.call_hook("Post", self, surface, deg, raypoint, shape, sdist)


  def get_closest_shape(self, scene, point):
    closest = None
    lowest = None

    for shape in scene:
      if closest is None and lowest is None:
        closest = shape
        lowest = shape.sdist(self, point)
      else:
        sdist = shape.sdist(self, point)
        if sdist < lowest:
          lowest = sdist
          closest = shape

    return closest, lowest


  def reset_lookdir(self):
    self.lookdir = vector.Vector(0.0001, 0)

  def quit_render(self):
    self.should_quit_render = True

  def set_detail(self, detail):
    self.detail = detail

  def set_pos(self, pos):
    self.pos = pos

  def set_max_distance(self, distance):
    self.max_distance = distance


  ####
  # hooks

  def add_hook(self, hookname, callback):
    if hookname in self.hooks:
      self.hooks[hookname] = callback
    else:
      raise Exception("Invalid hook name idiot")

  def call_hook(self, hookname, *args):
    self.hooks[hookname](*args)
