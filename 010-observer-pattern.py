class Subject(object): #Represents what's being observed
  def __init__(self):
    self._observers = []

  def attach(self, observer):
    if observer not in self._observers:
      self._observers.append(observer)

  def detach(self, observer):
    try:
      self._observers.remove(observer)
    except ValueError:
      pass

  def notify(self, modifier=None):
    for observer in self._observers:
      if modifier != observer:
        observer.update(self)


class Core(Subject):
  def __init__(self, name=''):
    Subject.__init__(self)
    self._name = name
    self._temp = 0

  @property
  def temp(self):
    return self._temp

  @temp.setter
  def temp(self, temp):
    self._temp = temp
    self.notify(self)


class TempViewer():
  def __init__(self, name=''):
    self._name = name
    self._notifications = ''

  def update(self, subject):
    self._notifications = self._notifications + self._name + ": " + subject._name + ": " + str(subject._temp) + "|" 

  def show_notifications(self):
    return self._notifications


core = Core('Core')
viewer = TempViewer('Viewer')

core.attach(viewer)

core.temp = 100
core.temp = 60

core.detach(viewer)

core.temp = 90

print(viewer.show_notifications())