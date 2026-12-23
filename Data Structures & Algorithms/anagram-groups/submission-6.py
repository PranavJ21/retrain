class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        rs = defaultdict(list)

        for s in strs:
            sortedS = ''.join(sorted(s))
            rs[sortedS].append(s)
        
        return list(rs.values())