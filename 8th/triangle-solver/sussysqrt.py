import math

#ended up not using this

#https://codereview.stackexchange.com/questions/144041/reduce-square-root-to-simplest-radical-form
#thakn you stackoverflow

def perfect_square(limit):  
  accumulation_list = [1]
  index, increment = 0, 3
  while accumulation_list[-1] + increment <= limit:
    accumulation_list.append(accumulation_list[index] + increment)
    index += 1 
    increment = 2 * index + 3
  return accumulation_list


def reduced_sqrt(n):
  """Print most reduced form of square root of n"""

  if n < 0: #negative
    return "Input Invalid"

  if math.sqrt(n).is_integer(): #perfect square!
    print(int(math.sqrt(n)))
    return (int(math.sqrt(n)), None)

  # Find perfect squares that are factors of n
  factors = [square for square in perfect_square(n/2) if n % square == 0 and square > 1]
  if len(factors) == 0:
    return (None, n) # Square root is irreducible
  else:
    a = int(math.sqrt(max(factors))) # Coefficient
    b = int(n / max(factors)) # Argument of the square root
    return (a, b) # Reduced square root