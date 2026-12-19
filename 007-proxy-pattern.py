import time

class Producer:
  """Define the resource-intensive object to instantiate"""
  def produce(self):
    print('Producer is working hard')

  def meet(self):
    print('Producer has time to meet you now!')


class Proxy:
  """Define the relatively less resource-intensive proxy instantiate"""
  def __init__(self):
    self.occupied = 'No'
    self.producer = None

  def produce(self):
    """Check if the Producer is available"""
    print('Checking if the Producer is available')

    if self.occupied == 'No':
      #If the producer is available, create a producer object
      self.producer = Producer()
      time.sleep(2)

      #Make the producer meet the guest
      self.producer.meet()
    else:
      time.sleep(2)
      print('Producer busy!')

#Instantiate a Proxy
proxy = Proxy()

#Make the proxy: Artist produce until Producer is available
proxy.produce()

#Change state to occupied
proxy.occupied = 'Yes'

#Make the producer produce
proxy.produce()