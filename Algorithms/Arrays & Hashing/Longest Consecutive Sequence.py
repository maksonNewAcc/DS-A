from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            if not nums:
                    return 0
            numSet=set(nums)
            count=1
            for num in numSet:
                    newCount=1
                    if (num-1) not in numSet:
                            while num+1 in numSet:
                                    num+=1
                                    newCount+=1
                            if newCount>count:
                                    count=newCount
            return count
  
def main():
        nums=[10, 4, 20, 1, 3, 2]
        sol=Solution()
        print(sol.longestConsecutive(nums))
            
if __name__ == "__main__":
            main()