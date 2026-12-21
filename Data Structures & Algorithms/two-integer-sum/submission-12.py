class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        for value, key in enumerate(nums):
            indices[key] = value

        print(indices)

        for value, key in enumerate(nums):
            diff = target - key
            if diff in indices and indices[diff] != value:
                return [value, indices[diff]]
        
        return []