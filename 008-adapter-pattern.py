class Korean:
  '''Korean Speaker'''
  def __init__(self):
    self.name = 'Korean'

  def speak_korean(self):
    return 'An-neyong?'


class British:
  '''British Speaker'''
  def __init__(self):
    self.name = 'British'

  '''Note the different method name here!'''
  def speak_english(self):
    return 'Hello!'


class Adapter():
  '''This changes the generic method name to individualized method name'''
  def __init__(self, object, **adapted_method):
    '''Change the name of the method'''
    self.object =  object
    self.__dict__.update(adapted_method)

  def __getattr__(self, attr):
    return getattr(self.object, attr)


objects = []

korean = Korean()
british = British()

objects.append(Adapter(korean, speak=korean.speak_korean))
objects.append(Adapter(british, speak=british.speak_english))

for obj in objects:
  print("{} says '{}'".format(obj.name, obj.speak()))