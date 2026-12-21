class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #init list of (number, index)
        A = []

        for i, num in enumerate(nums):
            A.append([num, i])

        #sort
        A.sort()

        #initialize 2 pointers- start and end, add up.
        #if they equal target, done.
        #if smaller, move smaller pointer up by 1, else
        #move larger pointer up by 1. return indices

        i, j = 0, len(nums) - 1

        while i < j:
            cur = A[i][0] + A[j][0]
            
            if cur == target:
                return [min(A[i][1], A[j][1]),
                        max(A[i][1], A[j][1])]
            elif cur < target:
                i += 1
            else:
                j -= 1
        
        return []