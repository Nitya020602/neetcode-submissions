class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=[]
        for i,num in enumerate(nums):
            j=i+1
            k=len(nums)-1
            while j<k:
                if nums[i]+nums[j]+nums[k]==0:
                    if [nums[i],nums[j],nums[k]] not in result:
                        result.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                if nums[i]+nums[j]+nums[k]>0:
                    k-=1
                if nums[i]+nums[j]+nums[k]<0:
                    j+=1
                
        return result