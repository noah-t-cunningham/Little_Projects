import unittest
import random
from Contains_Duplicate_LC217.solution import Solution

class Test_Solution(unittest.TestCase):    
    def test_noDupe1(self):
        nums = [9, 4, 2, 6, 0, 1, 3, 5, 8, 7]
        s = Solution()
        self.assertEqual(s.containsDuplicate(nums), False)
    def test_noDupe2(self):
        nums = list(range(1000))
        random.seed(42) 
        random.shuffle(nums)
        s = Solution()
        self.assertEqual(s.containsDuplicate(nums), False)
    def test_yesDupe1(self):
        nums = [9, 4, 2, 6, 0, 1, 3, 5, 8, 9]
        s = Solution()
        self.assertEqual(s.containsDuplicate(nums), True)
    def test_yesDupe2(self):
        nums = list(range(999))
        random.seed(7)
        random.shuffle(nums)
        nums.append(random.randint(0, 999))
        s = Solution()
        self.assertEqual(s.containsDuplicate(nums), True)

if __name__ == "__main__":
    unittest.main()