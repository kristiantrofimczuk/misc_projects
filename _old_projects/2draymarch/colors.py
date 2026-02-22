black = (0, 0, 0)

white = (255, 255, 255)
blue = (50, 50, 255)
red = (255, 50, 50)

green = (50, 255, 50)

very_dark_red =  (60, 10, 10)
very_dark_blue = (10, 10, 60)

def deg_to_rgb(detail, deg):
  scaled = (255 / (360 * detail) ) * deg

  r = scaled
  g = 255-scaled
  b = 255

  return (int(r), int(g), int(b))

