class Pet():
  def __init__(self, name):
    self._name = name
    self._sound = 'silence'

  def __eq__(self, other):
    if isinstance(other, Pet):
      return self._sound == other._sound
    return NotImplemented

  def __string__(self):
    return f'{self._name} | {self._sound}'

  def speak(self):
    return self._sound

class Dog(Pet):
  def __init__(self, name):
    Pet.__init__(self, name)
    self._sound = 'Woff!'

class Cat(Pet):
  def __init__(self, name):
    Pet.__init__(self, name)
    self._sound = 'Meow!'

class Pig(Pet):
  def __init__(self, name):
    Pet.__init__(self, name)
    self._sound = 'Oink!'

def get_pet(pet='dog'):
  pets = dict(dog=Dog('Pixel'), cat=Cat('Mercan'), pig=Pig('Lovi'))
  return pets[pet]


cat = get_pet('cat')

print(cat.speak())