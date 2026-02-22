from math import sin, cos, tan, radians
from settings import fov

class Vec3:
  x = 0
  y = 0
  z = 0
  w = 1

  def __init__(self, x=0, y=0, z=0, w=1):
    self.x = x
    self.y = y
    self.z = z
    self.w = w

  def length_sqr(self):
    return self.x**2 + self.y**2 + self.z**2

  def length(self):
    return self.length_sqr() ** 0.5

  def dot(self, other):
    return (self.x * other.x +
            self.y * other.y +
            self.z * other.z )

  def cross(self, other):
    return Vec3(self.y * other.z - self.z * other.y,
                self.z * other.x - self.x * other.z,
                self.x * other.y - self.y * other.x
                )

  def normalize(self):
    le = self.length()

    if le != 0:
      self.x /= le
      self.y /= le
      self.z /= le

  def get_normalized(self):
    new = self.copy()
    new.normalize()
    return new
  
  def copy(self):
    return Vec3(self.x, self.y, self.z, self.w)

  def __add__(self, other):
    if isinstance(other, (int, float)):
      return Vec3(self.x + other, self.y + other, self.z + other)
    elif isinstance(other, Vec3):
      return Vec3(self.x + other.x,
                  self.y + other.y,
                  self.z + other.z
                  )

  def __sub__(self, other):
    if isinstance(other, (int, float)):
      return Vec3(self.x - other, self.y - other, self.z - other)
    elif isinstance(other, Vec3):
      return Vec3(self.x - other.x,
                  self.y - other.y,
                  self.z - other.z
                  )

  def __mul__(self, other):
    if isinstance(other, (int, float)):
      return Vec3(self.x * other, self.y * other, self.z * other)
    elif isinstance(other, Vec3):
      return Vec3(self.x * other.x,
                  self.y * other.y,
                  self.z * other.z
                  )
    elif isinstance(other, Matrix):
      new = Vec3()

      m = other.m
      new.x = self.x * m[0][0] + self.y * m[0][1] + self.z * m[0][2] + self.w * m[0][3]

      new.y = self.x * m[1][0] + self.y * m[1][1] + self.z * m[1][2] + self.w * m[1][3]

      new.z = self.x * m[2][0] + self.y * m[2][1] + self.z * m[2][2] + self.w * m[2][3]

      new.w = self.x * m[3][0] + self.y * m[3][1] + self.z * m[3][2] + self.w * m[3][3]

      return new

  def __truediv__(self, other):
    if isinstance(other, (int, float)):
      if other != 0:
        return Vec3(self.x / other, self.y / other, self.z / other)
      return Vec3()
    elif isinstance(other, Vec3):
      newx = 0
      newy = 0
      newz = 0

      if other.x != 0:
        newx = self.x / other.x
      if other.y != 0:
        newy = self.y / other.y
      if other.z != 0:
        newz = self.z / other.z

      return Vec3(newx, newy, newz)

  def __repr__(self):
    return f"Vec3({self.x}, {self.y}, {self.z})"

# 4x4 matrix
class Matrix:
  m = []
  def __init__(self, lis):
    self.m = lis

  def make_rotateX(self, theta):
    theta = radians(theta)

    st = sin(theta)
    ct = cos(theta)
    
    self.m = [
      [ 1,  0,  0,  0 ],
      [ 0,  ct, st, 0 ],
      [ 0, -st, ct, 0 ],
      [ 0,  0,  0,  1 ]
    ]

  def make_rotateY(self, theta):
    theta = radians(theta)

    st = sin(theta)
    ct = cos(theta)

    self.m = [
      [  ct, 0, st, 0 ],
      [  0,  1, 0,  0 ],
      [ -st, 0, ct, 0 ],
      [  0,  0, 0,  1 ]
    ]

  def make_rotateZ(self, theta):
    theta = radians(theta)

    st = sin(theta)
    ct = cos(theta)

    self.m = [
      [  ct, st, 0, 0 ],
      [ -st, ct, 0, 0 ],
      [  0,  0,  1, 0 ],
      [  0,  0,  0, 1 ]
    ]

  def make_pointat(self, from_, to):

    tmp = Vec3(0, 1, 0)


    forward = to - from_
    forward.normalize()


    a = forward * tmp.dot(forward)
    up = tmp - a

    up.normalize()


    right = up.cross(forward)


    # self.m = [
    #   [ right  .x, right  .y, right  .z, 0 ],
    #   [ up     .x, up     .y, up     .z, 0 ],
    #   [ forward.x, forward.y, forward.z, 0 ],
    #   [ from_  .x, from_  .y, from_  .z, 1 ]
    # ]

    self.m = [
      [ right.x, up.x, forward.x, from_.x ],
      [ right.y, up.y, forward.y, from_.y ],
      [ right.z, up.z, forward.z, from_.z ],
      [ 0,       0,    0,         1       ]
    ]

  def make_lookat(self, from_, to):
    # vec3 zaxis = normalize(at - eye);    
    # vec3 xaxis = normalize(cross(zaxis, up));
    # vec3 yaxis = cross(xaxis, zaxis);

    # negate(forward);

    # mat4 viewMatrix = {
    #   vec4(right.x, right.y, right.z, -dot(right, eye)),
    #   vec4(up.x, up.y, up.z, -dot(up, eye)),
    #   vec4(forward.x, forward.y, forward.z, -dot(forward, eye)),
    #   vec4(0, 0, 0, 1)
    # };
    tmp = Vec3(0, 1, 0)


    forward = to - from_
    forward.normalize()


    a = forward * tmp.dot(forward)
    up = tmp - a

    up.normalize()


    right = up.cross(forward)

    self.m = [
      [right.x, right.y, right.z, -right.dot(from_)],
      [up.x, up.y, up.z, -up.dot(from_)],
      [forward.x, forward.y, forward.z, -forward.dot(from_)],
      [0, 0, 0, 1]
    ]

  def update_screen_size(self, width, height):
    ratio = height / width

    # 1 / tan( fov / 2 )
    tfov = 1 / tan( radians(fov) / 2 )
    self.m[0][0] = ratio * tfov

  @staticmethod
  def identity():
    return Matrix([
      [1, 0, 0, 0],
      [0, 1, 0, 0],
      [0, 0, 1, 0],
      [0, 0, 0, 1]
    ])

class Tri:
  color = (255, 255, 255)
  v = []

  def __init__(self, *verts):

    self.color = (255, 255, 255)
    self.v = []

    for vrt in verts:
      self.v.append(vrt)

  def copy(self):
    # need to call .copy on the verts or else tri_transformed will have the literal same verts as tri which will cause the model to zoom off into distance which is pretty funny
    return Tri(self.v[0].copy(), self.v[1].copy(), self.v[2].copy())

  def __repr__(self):

    return f"Tri(\n{self.v[0]},\n{self.v[1]},\n{self.v[2]}\n)"

class Mesh:
  t = []

  def __init__(self, *tris):

    self.t = []

    for tri in tris:
      self.t.append(tri)



def load_obj(path):
  tris = []
  with open(path, 'r') as f:
    verts = {}
    vindex = 0
    for line in f.readlines():
      if line[0] == 'v':
        vindex += 1

        spl = line.split(' ')
        verts[vindex] = Vec3(float(spl[1]), float(spl[2]), float(spl[3].strip()))

        #print(vindex)
      if line[0] == 'f':
        spl = line.split(' ')
        ind1 = spl[1]
        ind2 = spl[2]
        ind3 = spl[3]


        if ind1[-2:] == "//":
          #print(ind1)
          ind1 = ind1[:-2]
          #print(ind1)
    
        if ind2[-2:] == "//":
          ind2 = ind2[:-2]

        if ind3[-3:-1] == "//":
          ind3 = ind3[:-3]

        tris.append(Tri(
          verts[int(ind1)],
          verts[int(ind2)],
          verts[int(ind3.strip())]
          ))

  return Mesh(*tris)

def cmp_tri_z(a, b):

  z1 = (a.v[0].z + a.v[1].z + a.v[2].z) / 3
  z2 = (b.v[0].z + b.v[1].z + b.v[2].z) / 3

  if z1 > z2:
    return -1
  elif z1 < z2:
    return 1
  else:
    return 0
 