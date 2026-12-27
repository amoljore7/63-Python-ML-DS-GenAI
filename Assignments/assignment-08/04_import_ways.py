# Question 4: Different ways to import a module (import, from import, as alias, import *).

import m04_my_maths                  # 1) whole module
print(m04_my_maths.Square(4))

from m04_my_maths import Square      # 2) only what is needed
print(Square(5))

import m04_my_maths as M             # 3) alias
print(M.Cube(2))

from m04_my_maths import *           # 4) everything (not recommended)
print(Cube(3))
