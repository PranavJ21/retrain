class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        nums = sorted(nums)
        l = len(nums)
        mid = l // 2

        return nums[mid]
        
        if l < 4:
            return nums[mid]

        if nums[mid] == nums[mid + 1] and nums[mid - 1] == nums[mid]:
            return nums[mid]
        
        if nums[mid-1] == nums[mid-2] and nums[mid] == nums[mid-1]:
            return nums[mid-1]
        
        if nums[mid + 1] == nums[mid + 2] and nums[mid] == nums[mid+1]:
            return nums[mid+1]