import unittest
import random
from sympy import fibonacci as fib
from Climbing_Stairs_LC70.solution import Solution

class Test_Solution(unittest.TestCase):    
     def test_1_to_100(self):
        s = Solution()
        for n in range(1, 101):
            with self.subTest(n=n):  # keeps track of which n fails
                self.assertEqual(s.climbStairs(n), fib(n+1))
    


if __name__ == "__main__":
    unittest.main()