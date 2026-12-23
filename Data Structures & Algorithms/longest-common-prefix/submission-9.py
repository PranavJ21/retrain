class TrieNode:
    def __init__(self):
        self.children = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
    
    def lcp(self, word: str, prefixLen: int) -> int:
        node = self.root
        for i in range(min(len(word), prefixLen)):
            if word[i] not in node.children:
                return i
            node = node.children[word[i]]
        return min(len(word), prefixLen)

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        
        mn = 0
        for i in range(1, len(strs)):
            if len(strs[mn]) > len(strs[i]):
                mn = i
        
        trie = Trie()
        trie.insert(strs[mn])
        prefixLen = len(strs[mn])

        for i in range(len(strs)):
            prefixLen = trie.lcp(strs[i], prefixLen)
        
        return strs[0][:prefixLen]
        