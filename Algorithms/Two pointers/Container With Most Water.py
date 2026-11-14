from typing import List


class Solution:
    def maxArea(self, heights: list[int]) -> int:
        max_volume=0
        index_right=len(heights)-1
        index_left=0
        while index_left<index_right:
            current_volume=min(heights[index_right],heights[index_left])*(index_right-index_left)
            if current_volume > max_volume:
                max_volume=current_volume
            if heights[index_right] > heights[index_left]:
                index_left+=1
            else:
                index_right-=1


            
        return max_volume


def main():
    height = [1,7,2,5,4,7,3,6]
    sol = Solution()
    return sol.maxArea(heights=height)


if __name__ == "__main__":
    print(main())