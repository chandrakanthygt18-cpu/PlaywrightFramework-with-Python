# import sys
# sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/package 1")
# sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/package 1/package 2")
#
# import module1
# module1.display()
# import module2
# module2.show()



import sys
sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/package 1")
sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/package 1/package 2")

from module1 import *
from module2 import *
display()
show()