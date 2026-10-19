from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            n=len(nums)
            base=[1]*n
            
            lproduct=1
            
            for i in range(n):
                  base[i]=lproduct
                  lproduct*=nums[i]

            rproduct=1  

            for i in range(n-1,-1,-1):
                    base[i]*=rproduct
                    rproduct*=nums[i]
            return base
           
            
                  
                  
            
  
def main():
            sol=Solution()
            print(sol.productExceptSelf([1 , 2 , 3 , 4]))
            


      
if __name__ == "__main__":
            main()