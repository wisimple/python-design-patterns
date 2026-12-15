class Dog:
  '''One of the objects to be returned'''

  def speak(self):
    return 'Woof!'

  def __str__(self):
    return 'Dog'


class DogFactory:
  '''Concrete Factory'''

  def get_pet(self):
    '''Returns a Dog object'''
    return Dog()

  def get_food(self):
    '''Returns a DogFood object'''
    return 'Dog Food!'


class PetStore:
  '''PetStore houses our Abstract Factory'''

  def __init__(self, pet_factory=None):
    '''PetFactory is our Abstract Factory'''

    self._pet_factory = pet_factory

  def show_pet(self):
    '''Utility method to display the details of the objects returned'''

    pet = self._pet_factory.get_pet()
    pet_food = self._pet_factory.get_food()

    print(f"Our pet is '{pet}'")
    print(f"Out pet says hello by '{pet.speak()}'")
    print(f"Its food is {pet_food}")


# Create a Concrete Factory
factory = DogFactory()

# Create a pet store housing our Abstract Factory
store = PetStore(factory)

# Invoke the utility method to show the details of our pet
store.show_pet()