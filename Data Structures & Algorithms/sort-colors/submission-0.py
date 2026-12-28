class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pos = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                nums[pos], nums[i] = nums[i], nums[pos]
                pos += 1

        for i in range(pos, len(nums)):
            if nums[i] == 1:
                nums[pos], nums[i] = nums[i], nums[pos]
                pos += 1