import unittest 

def multiply(a,b):
    return a * b
    
def add(a,b):
    return a + b

class Testcalculator(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(add(5,3), 15)
        self.assertEqual(add(5,4), 20)
        self.assertEqual(add(5,5), 25)
        self.assertEqual(add(5,6), 30)
        self.assertEqual(add(5,7), 35)
        self.assertEqual(add(5,8), 40)

        def test_add(self):
        self.assertEqual(add(5,3), 8)
        self.assertEqual(add(5,4), 9)
        self.assertEqual(add(5,5), 10)
        self.assertEqual(add(5,6), 11)
        self.assertEqual(add(5,7), 12)
        self.assertEqual(add(5,8), 13)

