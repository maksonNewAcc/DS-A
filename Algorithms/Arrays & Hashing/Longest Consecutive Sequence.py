"""
Longest Consecutive Sequence

Given an unsorted array of integers nums, return the length of the longest
sequence of consecutive numbers (e.g. 1, 2, 3, 4). Elements don't have to be
next to each other in the array. Must run in O(n) time.

Example: nums = [100, 4, 200, 1, 3, 2] -> 4  (sequence [1, 2, 3, 4])
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            # Empty input has no sequence
            if not nums:
                    return 0
            # Put numbers in a set: O(1) lookups and duplicates removed
            numSet=set(nums)
            # Longest sequence found so far (any single number counts as 1)
            count=1
            for num in numSet:
                    # Length of the sequence starting at this number
                    newCount=1
                    # Only start counting if num is the START of a sequence
                    # (num-1 missing). This keeps the whole thing O(n).
                    if (num-1) not in numSet:
                            # Walk forward while the next number exists
                            while num+1 in numSet:
                                    num+=1
                                    newCount+=1
                            # Keep the best length seen
                            if newCount>count:
                                    count=newCount
            return count

def main():
        nums=[10, 4, 20, 1, 3, 2]
        sol=Solution()
        print(sol.longestConsecutive(nums))  # expected 4 -> [1, 2, 3, 4]

if __name__ == "__main__":
            main()
