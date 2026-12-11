class Solution:
    def trap(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        Maxleft=left
        Maxright=right
        total_water=0
        while left<right:
            if height[Maxleft]<=height[Maxright]:
                left+=1
                watter=min(height[Maxleft],height[Maxright])-height[left]
                if watter>0:
                    total_water+=watter
                if height[Maxleft]<height[left]:
                    Maxleft=left
            else:
                right-=1
                watter=min(height[Maxleft],height[Maxright])-height[right]
                if watter>0:
                    total_water+=watter
                if height[Maxright]<height[right]:
                    Maxright=right            
        return total_water


def main():
    sol=Solution()
    return sol.trap(height=[0,1,0,2,1,0,1,3,2,1,2,1])



if __name__ == "__main__":
    print(main())