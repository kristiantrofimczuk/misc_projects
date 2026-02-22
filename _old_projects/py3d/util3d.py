# old util file not used anymore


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

  def __add__(self, val):
    return Vec3(self.x + val, self.y + val, self.z + val)

  def __sub__(self, other):
    return Vec3(self.x - other.x,
                self.y - other.y,
                self.z - other.z
                )

  def __truediv__(self, val):
    if val != 0:
      return Vec3(self.x / val, self.y / val, self.z / val)
    return Vec3()

  def __mul__(self, val):
    return Vec3(self.x * val, self.y * val, self.z * val)

  def to_list(self):
    return [self.x, self.y, self.z]
  
  def to_tuple(self):
    return (self.x, self.y, self.z)

  def to_list_2d(self):
    return [self.x, self.y]

  def to_tuple_2d(self):
    return (self.x, self.y)

  def copy(self):
    return Vec3(self.x, self.y, self.z)

  def length_sqr(self):
    return self.x**2 + self.y**2 + self.z**2

  def length(self):
    return self.length_sqr() ** 0.5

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

  def dot(self, other):
    return (self.x * other.x +
            self.y * other.y +
            self.z * other.z )

  def cross(self, other):
    return Vec3(self.y * other.z - self.z * other.y,
                self.z * other.x - self.x * other.z,
                self.x * other.y - self.y * other.x
                )

  def __repr__(self):
    return f"Vec3({self.x}, {self.y}, {self.z})"

class Tri:
  color = (255, 255, 255)
  verts = []
  def __init__(self, *verts):
    # prevent static
    self.color = (255, 255, 255)
    self.verts = []

    for vrt in verts:
      self.verts.append(vrt)

  def transform(self, other, mat, normalize=False):
    self.verts[0] = mat4x4_mul_vec(other.verts[0], mat)

    self.verts[1] = mat4x4_mul_vec(other.verts[1], mat)

    self.verts[2] = mat4x4_mul_vec(other.verts[2], mat)
    
    if normalize:
      self.verts[0] /= self.verts[0].w

      self.verts[1] /= self.verts[1].w

      self.verts[2] /= self.verts[2].w

  def copy(self):
    # need to call .copy on the verts or else tri_translated will have the literal same verts as tri which will cause the model to zoom off into distance which is pretty funny
    return Tri(self.verts[0].copy(),
    self.verts[1].copy(),
    self.verts[2].copy()
    )

  @staticmethod
  def create_empty():
    return Tri(Vec3(), Vec3(), Vec3())

class Mesh:
  tris = []
  def __init__(self, *tris):
    # prevent static
    self.tris = []

    for tri in tris:
      self.tris.append(tri)

class Matrix4x4:
  m = []
  def __init__(self, lis):
    # prevent static
    self.m = []

    if len(lis) != 4:
      raise Exception("Too little or too many rows for a 4x4 matrix")
    
    for row in lis:
      if len(row) != 4:
        raise Exception("Too little or too many columns for a 4x4 matrix")

      self.m.append(row)
  
  def update_screen_size(self, width, height):
    ratio = height / width

    # 1 / tan( fov / 2 )
    tfov = 1 / tan( radians(fov) / 2 )
    self.m[0][0] = ratio * tfov

  def set_rotation_X(self, theta):

    theta = radians(theta)

    ct = cos(theta)
    st = sin(theta)

    self.m[0][0] = 1

    self.m[1][1] = ct

    self.m[1][2] = st
    self.m[2][1] = -st

    self.m[2][2] = ct

    self.m[3][3] = 1


  def set_rotation_Y(self, theta):

    theta = radians(theta)

    ct = cos(theta)
    st = sin(theta)

    self.m[0][0] = ct
    self.m[0][2] = st

    self.m[1][1] = 1

    self.m[2][0] = -st
    self.m[2][2] = ct

    self.m[3][3] = 1

  def set_rotation_Z(self, theta):

    theta = radians(theta)

    ct = cos(theta)
    st = sin(theta)
  
    self.m[0][0] = ct
    self.m[0][1] = st

    self.m[1][0] = -st
    self.m[1][1] = ct

    self.m[2][2] = 1
    self.m[3][3] = 1

def mat4x4_mul_vec(vec, mat):

    new = Vec3()

    new.x = vec.x * mat.m[0][0] + vec.y * mat.m[1][0] + vec.z * mat.m[2][0] * vec.w + mat.m[3][0]

    new.y = vec.x * mat.m[0][1] + vec.y * mat.m[1][1] + vec.z * mat.m[2][1] * vec.w + mat.m[3][1]

    new.z = vec.x * mat.m[0][2] + vec.y * mat.m[1][2] + vec.z * mat.m[2][2] * vec.w + mat.m[3][2]

    new.w = vec.x * mat.m[0][3] + vec.y * mat.m[1][3] + vec.z * mat.m[2][3] * vec.w + mat.m[3][3]

    return new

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

  z1 = (a.verts[0].z + a.verts[1].z + a.verts[2].z) / 3
  z2 = (b.verts[0].z + b.verts[1].z + b.verts[2].z) / 3

  if z1 > z2:
    return -1
  elif z1 < z2:
    return 1
  else:
    return 0
