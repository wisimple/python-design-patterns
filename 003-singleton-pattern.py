class Borg:
  '''The Borg design pattern'''

  _shared_data = {} #Attribute dictionary

  def __init__(self):
    self.__dict__ = self._shared_data #Make an attribute dictionary

class Singleton(Borg):
  '''The Singleton class'''

  def __init__(self, **kwargs):
    Borg.__init__(self)
    self._shared_data.update(kwargs) #Update the attribute dictionary by inserting a new key-value pair

  def __str__(self):
    return str(self._shared_data)


x = Singleton(HTTP = 'Hypertext Transfer Protocol')

print(x)

y = Singleton(SMPT = 'Simple Mail Transfer Protocol')
print(y)