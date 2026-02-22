from util import Matrix

from settings import width, height, znear, zfar, fov

from math import tan, radians

# matrix used to convert coordinate to a pixel

# 1 / tan( fov / 2 )
tfov = 1 / tan( radians(fov) / 2 )
ratio = height / width
proj_mat = Matrix([

  #     x             y                              z  w
  # x [ ratio * tfov, 0,                             0, 0 ],
  # y [ 0,            tfov,                          0, 0 ],
  # z [ 0, 0,         zfar / (zfar - znear),            1 ],
  # w [ 0, 0,         (-zfar * znear) / (zfar - znear), 0 ]

  [ratio * tfov, 0,    0,                     0                               ],
  [0,            tfov, 0,                     0                               ],
  [0,            0,    zfar / (zfar - znear), (-zfar * znear) / (zfar - znear)],
  [0,            0,    1,                     0                               ]

])

view_mat = Matrix.identity()

camrot_mat_x = Matrix.identity()
camrot_mat_y = Matrix.identity()

#################

# initialize these to nothing, we set the rotation in main.py
rot_mat_x = Matrix.identity()

rot_mat_y = Matrix.identity()

rot_mat_z = Matrix.identity()
