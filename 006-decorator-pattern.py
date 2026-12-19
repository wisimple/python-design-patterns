from functools import wraps

def make_blink(function):
  """Defines decorator"""

  # This makes the decorator transparent in terms of name and docstring
  @wraps(function)

  def decorator():
    ret = function()
    return "<blink>" + ret + "</blink>"

  return decorator

def make_bold(function):
  @wraps(function)

  def decorator():
    ret = function()
    return "<b>" + ret + "</b>"

  return decorator

@make_bold
@make_blink
def hello_world():
  return "Hello World!"

print(hello_world())