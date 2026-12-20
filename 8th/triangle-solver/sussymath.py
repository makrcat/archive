import math
from sussycolors import *
from sussysqrt import *

#Area = 1/2 * a * c * sin(B)

def solve_sas(a, b, C):
  c = math.sqrt(a ** 2 + b ** 2 - 2 * a * b * math.cos(math.radians(C))) #why no decmial?
  A = math.degrees(math.acos((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
  B = math.degrees(math.acos((c ** 2 + a ** 2 - b ** 2) / (2 * c * a)))

  print(f"x = {a}")
  print(f"y = {b}")
  print(f"{colors.OKCYAN}z = {c}{colors.ENDC}")

  print(f"{colors.OKCYAN}∠X = {A}{colors.ENDC}")
  print(f"{colors.OKCYAN}∠Y = {B}{colors.ENDC}")
  print(f"∠Z = {C}")


def solve_sss(a, b, c):
  A = math.degrees(math.acos((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
  B = math.degrees(math.acos((c ** 2 + a ** 2 - b ** 2) / (2 * c * a)))
  C = math.degrees(math.acos((a ** 2 + b ** 2 - c ** 2) / (2 * a * b)))

  print(f"x = {a}")
  print(f"y = {b}")
  print(f"z = {c}")

  print(f"{colors.OKCYAN}∠X = {A}{colors.ENDC}")
  print(f"{colors.OKCYAN}∠Y = {B}{colors.ENDC}")
  print(f"{colors.OKCYAN}∠Z = {C}{colors.ENDC}")


def solve_asa(A, c, B):
  C = 180 - A - B
  #Law of sines state that sin(A) / a = sin(C) / c
  #OR a = sin(A) / (sin(C) / c) -> a = sin(A) * c / sin(C)
  
  #So then a / sin(A) = c / sin(C)
  #Therefore a = sin(A) * c / sin(C)
  a = math.sin(math.radians(A)) * c / math.sin(math.radians(C))
  b = math.sin(math.radians(B)) * c / math.sin(math.radians(C))

  print(f"{colors.OKCYAN}x = {a}{colors.ENDC}")
  print(f"{colors.OKCYAN}y = {b}{colors.ENDC}")
  print(f"z = {c}")

  print(f"∠X = {A}")
  print(f"∠Y = {B}")
  print(f"{colors.OKCYAN}∠Z = {C}{colors.ENDC}")


def solve_ssa(a, b, A):
  '''
  if A == 90:
    c = math.sqrt(a ** 2 + b ** 2)
    c_reduced_data = reduced_sqrt(a ** 2 + b ** 2)
    c_reduced = 0
    
    if c_reduced_data[0] == None:
      c_reduced = "\u221A " + str(int(c_reduced_data[1]))
    elif c_reduced_data[1] == None:
      c_reduced = c_reduced_data[0]
    else:
      c_reduced = str(int(c_reduced_data[0])) + " \u221A " + str(int(c_reduced_data[1]))

    B = math.degrees(math.acos((c ** 2 + a ** 2 - b ** 2) / (2 * c * a)))
    C = math.degrees(math.acos((a ** 2 + b ** 2 - c ** 2) / (2 * a * b)))

    print(f"x = {a}")
    print(f"y = {b}")
    print(f"{colors.OKCYAN}z = {c} = {c_reduced}{colors.ENDC}")
  
    print(f"∠X = {A}")
    print(f"{colors.OKCYAN}∠Y = {B}{colors.ENDC}")
    print(f"{colors.OKCYAN}∠Z = {C}{colors.ENDC}")
    '''

  # 4 5 60

  #else:
  #Law of sines state that sin(B) / b = sin(C) / c
  #Therefore sin(B) = b * sin(C) / c
  #Therefore B = asin(b * sin(C) / c)
  sin_B = b * math.sin(math.radians(A)) / a #Idk man
  #can't use b / a cuz not guaranteed right tri
  B = math.degrees(math.asin(sin_B)) #that was painful
  alt_B = 180 - B

  C = 180 - A - B
  c = math.sin(math.radians(C)) * a / math.sin(math.radians(A))

  alt_C = 180 - A - alt_B
  alt_c = math.sin(math.radians(alt_C)) * a / math.sin(math.radians(A))

  print(f"x = {a}")
  print(f"y = {b}")
  if (round(c) == round(alt_c)) or alt_c < 0:
    print(f"{colors.OKCYAN}z = {c}{colors.ENDC}")
  else:
    print(f"{colors.OKCYAN}z = {c} OR {alt_c}{colors.ENDC}")

  print(f"∠X = {A}")
  if (round(B) == round(alt_B) and round(C) == round(alt_C)) or (alt_B < 0 or alt_C < 0):
    print(f"{colors.OKCYAN}∠Y = {B}{colors.ENDC}")
    print(f"{colors.OKCYAN}∠Z = {C}{colors.ENDC}")
  else:
    print(f"{colors.OKCYAN}∠Y = {B} OR {alt_B}{colors.ENDC}")
    print(f"{colors.OKCYAN}∠Z = {C} OR {alt_C}{colors.ENDC}")

  #print("\nNumbers may be very similar if the triangle was concluded to be a right triangle (When using law of sines)")
  

#if A = 90 degrees PYTHAG
  #c = math.sqrt(a ** 2 + b ** 2)
  #find radical version too :)
  #reduced_sqrt (None, x), (x, None), (x, y) possibilities

  #then just use law of cosine to find B and C

#else
  #use law of sines to find B (sin(B)/b = sin(A)/a)
  #--> B has two answers, (B) and (180 - B)
  #for each:
      #now we have a, A, b, B
      #use 180 - A - B to find C
      #use law of sines again to find c

def solve_aas(A, B, a):
  C = 180 - A - B
  c = math.sin(math.radians(C)) * a / math.sin(math.radians(A))
  b = math.sin(math.radians(B)) * a / math.sin(math.radians(A))

  print(f"x = {a}")
  print(f"{colors.OKCYAN}y = {b}{colors.ENDC}")
  print(f"{colors.OKCYAN}z = {c}{colors.ENDC}")

  print(f"∠X = {A}")
  print(f"∠Y = {B}")
  print(f"{colors.OKCYAN}∠Z = {C}{colors.ENDC}")