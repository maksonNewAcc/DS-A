"""
Product of Array Except Self

Given an integer array nums, return an array answer where answer[i] is the
product of all elements of nums except nums[i]. Must run in O(n) time and
without using division.

Example: nums = [1, 2, 3, 4] -> [24, 12, 8, 6]
"""
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            n=len(nums)
            # Result array; each cell will become (product of left) * (product of right)
            base=[1]*n

            # Running product of everything to the LEFT of i
            lproduct=1

            # Pass 1 (left -> right): store prefix product in base[i],
            # then include nums[i] for the next position
            for i in range(n):
                  base[i]=lproduct
                  lproduct*=nums[i]

            # Running product of everything to the RIGHT of i
            rproduct=1

            # Pass 2 (right -> left): multiply prefix by suffix product,
            # then include nums[i] for the next position
            for i in range(n-1,-1,-1):
                    base[i]*=rproduct
                    rproduct*=nums[i]
            return base

def main():
            sol=Solution()
            print(sol.productExceptSelf([1 , 2 , 3 , 4]))  # expected [24, 12, 8, 6]

if __name__ == "__main__":
            main()
