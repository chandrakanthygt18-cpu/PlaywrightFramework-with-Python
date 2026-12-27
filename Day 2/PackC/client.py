import sys
sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/PackA")
sys.path.append("C:/Users/DELL/PycharmProjects/PythonProject1/Day 2/PackB")

import emp
import stu
e=emp.Employee('kjhjhg5r765','Devika Nair',50000)
e.displayemp()

s=stu.Student('x67x','Megha Nair','A+')
s.displaystu()

from emp import Employee
from stu import Student
empobj=Employee('x67x','Devika Nair',50000)
stuobj=Student('x67x','Megha Nair','B+')
empobj.displayemp()
stuobj.displaystu()

from emp import *
from stu import *
e1=Employee('x67x','Nayana Nair',50000)
s1=Student('x67x','Akeera Nair','A+')
e1.displayemp()
s1.displaystu()