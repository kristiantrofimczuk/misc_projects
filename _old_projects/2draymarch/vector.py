
from pygame.draw import line as drawline

from colors import blue

from math import sin, cos, radians

class Vector:
  def __init__(self, x=0, y=0):
    self.x = x
    self.y = y

  def length(self):
    return (self.x**2 + self.y**2) **0.5

  # return a new vector that points the same direction, but is only one unit long (vector.length will return 1)  
  def normalized(self):
    le = self.length()

    if le != 0:
      return Vector(self.x / le, self.y / le)
  
  # increase this vector's length by  amount  units
  # modifies this vector in place instead of returning a new one
  def step(self, amount):
    add = self.normalized()
    #print(add)
    add *= amount
    #print(add)

    # i would use self += add
    # but that doesn't work
    self.x += add.x
    self.y += add.y

  # rotates this vector clockwise by  deg  degrees
  # modifies this vector in place instead of returning a new one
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


  # return a new vector identical to this one
  def copy(self):
    return Vector(self.x+0, self.y+0)


  # Vector(0.5, 1.75) -> (0.5, 1.75)
  def totuple(self):
    return (self.x, self.y)

  # Vector(0, 1) -> (0, 1)
  def tointtuple(self):
    return (int(self.x), int(self.y))

  # draws this vector as a line
  #
  # surface is the surface to draw the line on
  #
  # color is the color of the line, defaults to blue
  #
  # base is the tail point from where the vector should be drawn
  # if base is not provided, it defaults to the origin
  def draw(self, surface, col=None, base=None):
    if base is None:
      base = Vector()

    if col is None:
      col = blue

    from_ = base.tointtuple()
    to    = (base + self).tointtuple()

    drawline(surface, col, from_, to)

  
  ####
  # STATIC METHODS
  @staticmethod
  def vmax(self, other):
    return Vector(max(self.x, other.x), max(self.y, other.y))

  ####
  # OPERATOR OVERLOADING

  # allow the vector to be passed into print()
  def __repr__(self):
    return f"Vector({self.x}, {self.y})"

  def __abs__(self):
    return Vector(abs(self.x), abs(self.y))

  # overload the + operator
  # works for both  Vector + Vector
  # and             Vector + Number
  def __add__(self, other):
    if isinstance(other, Vector):
      return Vector(self.x + other.x, self.y + other.y)

    if isinstance(other, (int, float)):
      return Vector(self.x + other, self.y + other)

  # overload the - operator
  # works for both  Vector - Vector
  # and             Vector - Number
  def __sub__(self, other):
    if isinstance(other, Vector):
      return Vector(self.x - other.x, self.y - other.y)

    if isinstance(other, (int, float)):
      return Vector(self.x - other, self.y - other)

  # overload the * operator
  # works for both  Vector * Vector
  # and             Vector * Number
  def __mul__(self, other):
    if isinstance(other, Vector):
      return Vector(self.x * other.x, self.y * other.y)

    if isinstance(other, (int, float)):
      return Vector(self.x * other, self.y * other)

  # overload the / operator
  # works for both  Vector / Vector
  # and             Vector / Number
  def __truediv__(self, other):
    if isinstance(other, Vector):
      return Vector(self.x / other.x, self.y / other.y)

    if isinstance(other, (int, float)):
      return Vector(self.x / other, self.y / other)