
from pygame.draw import circle as drawcircle
from pygame.draw import rect   as drawrect

from pygame import Rect

import vector

class Circle:
  def __init__(self, pos, radius):
    self.pos = pos
    self.radius = radius

  # return the signed distance, relative to the camera
  def sdist(self, camera, point):
    #return point.fromto( cam.fromto(self.pos) ).length() - self.radius

    #print(f"cam: {camera}, point: {point}")

    relpos = self.pos - camera.pos

    return (relpos - point).length() - self.radius

  # draws this circle
  #
  # surface is the surface to draw the circle on
  #
  # color is the color of the circle
  #
  # thick is the thickness of the circle border
  def draw(self, surface, color, thick):
    drawcircle(surface, color, self.pos.tointtuple(), self.radius, thick)


class Box:
  def __init__(self, pos, wh, radius=0):
    self.pos = pos
    self.wh = wh
    self.radius = radius

  # https://www.shadertoy.com/view/4dfXDn
  def sdist(self, camera, point):

    relpos = (self.pos - camera.pos) - point

    # correct the position
    # seems to be based on the center of the box by default
    relpos += self.wh / 2

    # for some reason it is twice as big without this
    half = vector.Vector(self.wh.x / 2, self.wh.y / 2)

    s = half - vector.Vector(self.radius, self.radius)

    d = abs(relpos) - s
    return min(max(d.x, d.y), 0.0) + (vector.Vector.vmax(d, vector.Vector(0, 0))).length() - self.radius


  def draw(self, surface, color, thick):
    rect = Rect(self.pos.x, self.pos.y, self.wh.x, self.wh.y)

    drawrect(surface, color, rect, width=thick, border_radius = self.radius)

"""
float boxDist(vec2 p, vec2 size, float radius)
{
	size -= vec2(radius);
	vec2 d = abs(p) - size;
  return min(max(d.x, d.y), 0.0) + length(max(d, 0.0)) - radius;
}
"""