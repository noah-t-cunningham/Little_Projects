import random

class Solution:   
    def containsDuplicate(self, nums: list[int]) -> bool:
        # looked at old submission... duhh just sort it dude...
        nums.sort()
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1]:
                return True
        return False
        '''
        also didnt work...
        nums1 = nums[0:len(nums)] 
        nums2 = nums[len(nums)+1:]
        dupe1 = []
        dupe2 = []
        for i in range(len(nums1)):
            if nums1[i] in dupe1:
                return True          
            dupe1.append(nums1[i])
        for i in range(len(nums2)):
            if nums1[i] in dupe2:
                return True          
            dupe2.append(nums2[i])
        return False
        
        also exceed time limit... with only one loop?... in operand must be
        time consuming... google confimrs is uses linear seach...
        dupe = []
        for i in range(len(nums)):
            if nums[i] in dupe:
                return True          
            dupe.append(nums[i])
        return False
        
        Exceeds time... find a faster solution
        for i in range(len(nums)):
            for j in range(len(nums)):
                print("i, j", nums[i], nums[j])
                if i != j:
                    if nums[i] == nums[j]:
                        return True
        return False
        '''
    
    def generateNums(self) -> list[int]:
        nums = []
        for i in range(random.randint(1, 999)):
            nums.appned(random.randint(1, 999)) 
        return nums


if __name__ == "__main__":
    None