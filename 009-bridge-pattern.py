class DrawCircleAPI1(object):
  def draw_circle(self, x, y, radius):
    print(f'API 1 drawing a circle at {x} {y} with radius {radius}')

class DrawCircleAPI2(object):
  def draw_circle(self, x, y, radius):
    print(f'API 2 drawing a circle at {x} {y} with radius {radius}')

class Circle(object):
  def __init__(self, x, y, radius, drawing_api):
    self._x = x
    self._y = y
    self._radius = radius
    self._drawing_api = drawing_api

  def draw(self):
    self._drawing_api.draw_circle(self._x, self._y, self._radius)

  def scale(self, percent):
    self._radius *= percent


circle_1 = Circle(1,2,3, DrawCircleAPI1())
circle_2 = Circle(1,2,3, DrawCircleAPI2())

circle_1.draw()
circle_2.draw()

