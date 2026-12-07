class Solution:
    def trap(self, height: List[int]) -> int:
        waterTrapped=0
        i,j=0,len(height)-1
        maxLeft=height[i]
        maxRight=height[j]
        while i<j:
            if maxLeft<maxRight:
                i+=1
                maxLeft=max(maxLeft,height[i])
                waterTrapped+=maxLeft-height[i]
            else:
                j-=1
                maxRight=max(maxRight,height[j])
                waterTrapped+=maxRight-height[j]
        return waterTrapped
