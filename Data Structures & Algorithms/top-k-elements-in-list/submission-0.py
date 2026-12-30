class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        #fill buckets
        for num, count in freq.items():
            buckets[count].append(num)

        #iterate from bottom, k times
        ans = []

        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                ans.append(num)

                if len(ans) >= k:
                    return ans
        
        return ans