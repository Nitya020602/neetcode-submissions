class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set(nums)
        result=0
        i=0
        while i<len(nums):
            if nums[i]-1 not in seen:
                start=nums[i]
                length=1
                while start+length in seen:
                    length+=1
                result=max(result,length)
            i+=1
        return result
