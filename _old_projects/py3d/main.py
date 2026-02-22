import pygame, sys
from time import time
from functools import cmp_to_key

import util

from settings import width, height

from matrices import proj_mat, view_mat, camrot_mat_x, camrot_mat_y, rot_mat_x, rot_mat_y, rot_mat_z

from models import cube

pygame.init()
# pygame.font.init()

screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)

pygame.display.set_caption("Cyberpunk 2077")

fpsfont = pygame.font.SysFont("dejavusansmono", 24)
#print(pygame.font.get_fonts())

#col = (255, 255, 255)

camera = util.Vec3()
lookdir = util.Vec3(0, 0, 1)

camyaw   = 0
#campitch = 0

light = {
  "dir": util.Vec3(1, -1, -1),
  #"color": (255, 88, 52)
  "color": (110, 255, 110)
}
light["dir"].normalize()

# rot_mat_z.set_rotation_Z(180)
# #rot_mat_y.set_rotation_Y(90)

# models from
# https://github.com/OneLoneCoder/videos
#teapot = util.load_obj("teapot.obj")
#models = [teapot, cube]
#models = [cube]
models = [util.load_obj("axis.obj")]

program_start = time()

rrr = 0
while True:
  frame_start = time()
  #print("lol")
  rrr += 1

  # rotate matrix, apply later
  #rot_mat_x.make_rotateX( (frame_start - program_start) * 30)
  #rot_mat_y.make_rotateY( (frame_start - program_start) * 60 )
  #rot_mat_z.make_rotateZ(10)

  rot_mat_z.make_rotateZ(90)
  rot_mat_y.make_rotateY(90)
  rot_mat_x.make_rotateX(90)

  #rot_mat_z.make_rotateZ((frame_start - program_start) * 10)

  #rot_mat_y.make_rotateY(rrr)

  for e in pygame.event.get():
    if e.type == pygame.QUIT:
      sys.exit()
    if e.type == pygame.VIDEORESIZE:
      #print(str(e))
      width = e.w
      height = e.h

      # comment this line for it to stretch instead of staying the same size
      proj_mat.update_screen_size(width, height)

  keys = pygame.key.get_pressed()

  forward = lookdir * 8

  if keys[pygame.K_w]:
    camera += forward
  if keys[pygame.K_s]:
    camera -= forward

  if keys[pygame.K_SPACE]:
    camera.y -= 1
  if keys[pygame.K_LSHIFT]:
    camera.y += 1

  if keys[pygame.K_RIGHT]:
    camyaw += 4
  if keys[pygame.K_LEFT]:
    camyaw -= 4
  
  # if keys[pygame.K_UP]:
  #   campitch -= 4
  # if keys[pygame.K_DOWN]:
  #   campitch += 4

  screen.fill((90, 190, 255))
  for mdl in models:
    tris_to_draw = []
    for mtri in mdl.t:

      tri_transformed = mtri.copy()

      # rotate
      # Z
      tri_transformed.v[0] *= rot_mat_z
      tri_transformed.v[1] *= rot_mat_z
      tri_transformed.v[2] *= rot_mat_z

      # Y
      tri_transformed.v[0] *= rot_mat_y
      tri_transformed.v[1] *= rot_mat_y
      tri_transformed.v[2] *= rot_mat_y

      # X
      tri_transformed.v[0] *= rot_mat_x
      tri_transformed.v[1] *= rot_mat_x
      tri_transformed.v[2] *= rot_mat_x

      # offset away from origin
      tri_transformed.v[0].z += 33.0
      tri_transformed.v[1].z += 33.0
      tri_transformed.v[2].z += 33.0


      # calculate normal
      line1 = tri_transformed.v[1] - tri_transformed.v[0]
      line2 = tri_transformed.v[2] - tri_transformed.v[0]

      normal = line1.cross(line2)

      # similarity between light dir and normal = brightness
      brightness = normal.get_normalized().dot(light["dir"])

      # range from (-1 to 1) to (0 to 2)
      brightness += 1

      # range from (0 to 2) to (0 to 1)
      brightness /= 2

      # scale to color
      lc = light["color"]

      R = brightness * lc[0]
      G = brightness * lc[1]
      B = brightness * lc[2]

      tri_transformed.color = (R, G, B)

      camrot_mat_y.make_rotateY(camyaw)
      # camrot_mat_x.make_rotateX(campitch)

      lookdir = util.Vec3(0, 0, 1)
      lookdir *= camrot_mat_y
      lookdir *= camrot_mat_x

      target = camera + lookdir

      #target = camera + lookdir

      view_mat.make_lookat(camera, target)


      tri_transformed.v[0] *= view_mat
      tri_transformed.v[1] *= view_mat
      tri_transformed.v[2] *= view_mat


      # only draw if triangle is facing the camera
      if normal.dot(tri_transformed.v[0] - camera) < 0:

        # 3D --> 2D
        tri_transformed.v[0] *= proj_mat
        tri_transformed.v[1] *= proj_mat
        tri_transformed.v[2] *= proj_mat

        tri_transformed.v[0] /= tri_transformed.v[0].w
        tri_transformed.v[1] /= tri_transformed.v[1].w
        tri_transformed.v[2] /= tri_transformed.v[2].w


        # range from (-1 to 1) to (0 to 2)
        tri_transformed.v[0].x += 1
        tri_transformed.v[0].y += 1

        tri_transformed.v[1].x += 1
        tri_transformed.v[1].y += 1

        tri_transformed.v[2].x += 1
        tri_transformed.v[2].y += 1

        # scale to screen
        tri_transformed.v[0].x *= width / 2
        tri_transformed.v[0].y *= height / 2

        tri_transformed.v[1].x *= width / 2
        tri_transformed.v[1].y *= height / 2

        tri_transformed.v[2].x *= width / 2
        tri_transformed.v[2].y *= height / 2

        # list will be sorted then drawn
        tris_to_draw.append(tri_transformed)

    # ms painter's algorithm
    tris_to_draw = sorted(tris_to_draw, key=cmp_to_key(util.cmp_tri_z))

    for tri in tris_to_draw:

      pygame.draw.polygon(screen, tri.color, (
        (tri.v[0].x, tri.v[0].y),
        (tri.v[1].x, tri.v[1].y),
        (tri.v[2].x, tri.v[2].y)
      ), width=0)

  fps = round(1 / (time() - frame_start), 3)

  fpstext = fpsfont.render(f"FPS: {fps}", False, (255, 0, 0))

  screen.blit(fpstext, (4, 4))


  #pygame.draw.rect(screen, col, pygame.Rect(200, 200, 20, 20))

  pygame.display.flip()
