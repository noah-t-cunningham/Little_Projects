import random

class Solution:   
    def climbStairs(self, n: int) -> int:
        # (n = 1: 1) (n = 2: 2) (n = 3: 3) 
        # (n = 4: 5)
        # (n = 5: 8)
        # (n = 6: 13)... pretty sure its a fib series...
        """ well do a fib series... i would like to figure out an alternate way to accomplish however..."""
        fib = [0, 1]
        for i in range(1, n):
            next_fib = fib[i-1] + fib[i]
            fib.append(next_fib)
            print(fib)
        output = fib[n-1] + fib[n]
        return output

        """ gonna try to do some math to get the answer, then i thought let me count out a few more examples of n"""
        # ways = 0
        # x = n
        # two_into = x//2 
        # reamin = x % (two_into*2)
        # one_into = x
        """ my thinking was to guess every combination of 1s and 2s that go into a number using a while loop, then appending the combo to a list and returning the len of that list... doenst seem to promising though... pretty sure i could solve with with a remainder and division. """
        # step = 0
        # way = []
        # way_list = []
        # comp = True
        # x = n
        # while comp is True:  
        #     print("1: ",x)  
        #     if x-1 > -1:
        #         way.append(1)
        #         x = x-1
        #         print("2: ",x)  
        #     if x-2 > -1:
        #         way.append(2)
        #         x = x-2
        #         print("3: ",x)  
        #     if x == 0:
        #         way_list.append(way)
        #         comp = False
        #         print("4: ",x)  
        # print(way_list)


if __name__ == "__main__":
    None