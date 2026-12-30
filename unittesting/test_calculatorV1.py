import unittest
from calculatorV1 import CalculatorV11

class TestCalculatorV1(unittest.TestCase):
    def test_addition(self):
        obj1=CalculatorV11(100,200)
        result=obj1.cal_add()
        print('Positive Numbers Result:', result)
        self.assertEqual(result,300)

    def test_add_2_negative_numbers(self):
        obj2=CalculatorV11(-100,-200)
        result=obj2.cal_add()
        print('Negative NUmbers Result:',result)
        self.assertEqual(result,-300)



