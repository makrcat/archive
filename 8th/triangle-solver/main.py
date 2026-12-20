9
import math
from sussymath import *
from sussycolors import *

while True:
  print('''What triangle are we trying to solve?
  - SSS
  - SSA
  - SAS
  - ASA
  - AAS''')
  formation = input(f"{colors.OKBLUE}>>> ")
  
  print(f"{colors.ENDC}-------------------------")
  
  if formation.lower().strip() == "sas":
    print('''Input format:
  x - length of side a
  ∠Z - angle opposite side z (between x and y)
  y - length of side b''')

    print("")
    
    x = float(input(f"{colors.OKBLUE}>>> Input x: "))
    Z = float(input(f"{colors.OKBLUE}>>> Input ∠Z (in degrees): "))
    y = float(input(f"{colors.OKBLUE}>>> Input y: "))
  
    print(f"{colors.ENDC}")
    solve_sas(x, y, Z)
    print("-------------------------")
  
  elif formation.lower().strip() == "sss":
    print('''Input format:
  x - length of side x
  y - length of side y
  z - length of side z''')

    print("")
    
    x = float(input(f"{colors.OKBLUE}>>> Input x: "))
    y = float(input(f"{colors.OKBLUE}>>> Input y: "))
    z = float(input(f"{colors.OKBLUE}>>> Input z: "))
  
    print(f"{colors.ENDC}")
    solve_sss(x, y, z)
    print("-------------------------")

  elif formation.lower().strip() == "asa":
    print('''Input format:
  ∠X - angle X
  z - side z between X and Y
  ∠Y - angle Y''')

    print("")
    
    X = float(input(f"{colors.OKBLUE}>>> Input ∠A (in degrees): "))
    z = float(input(f"{colors.OKBLUE}>>> Input c: "))
    Y = float(input(f"{colors.OKBLUE}>>> Input ∠B (in degrees): "))
  
    print(f"{colors.ENDC}")
    solve_asa(X, z, Y)
    print("-------------------------")

  elif formation.lower().strip() == "ssa":
    print('''Input format:
  x - length of side x
  y - length of side y
  ∠X - angle opposite x''')

    print("")
    
    x = float(input(f"{colors.OKBLUE}>>> Input x: "))
    y = float(input(f"{colors.OKBLUE}>>> Input y: "))
    X = float(input(f"{colors.OKBLUE}>>> Input ∠X (in degrees): "))
  
    print(f"{colors.ENDC}")
    solve_ssa(x, y, X)
    print("-------------------------")

  elif formation.lower().strip() == "aas":
    print('''Input format:
  ∠X - angle X
  ∠Y - angle Y
  x - length of side x (opposite ∠X)''')

    print("")
    
    X = float(input(f"{colors.OKBLUE}>>> Input ∠X (in degrees): "))
    Y = float(input(f"{colors.OKBLUE}>>> Input ∠Y (in degrees): "))
    x = float(input(f"{colors.OKBLUE}>>> Input x: "))
  
    print(f"{colors.ENDC}")
    solve_aas(X, Y, x)
    print("-------------------------")
    
  else:
    print(f"{colors.FAIL}I don't recognize that formation.{colors.ENDC}")
    