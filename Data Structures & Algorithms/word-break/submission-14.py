class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        maxLen = -1
        for word in wordDict:
            maxLen = max(maxLen, len(word))
        cache = {}
        def dfs(i):
            if i in cache:
                return cache[i]
            if i >= len(s):
                return True
            cache[i] = False
            for word in wordDict:
                if s[i: i + len(word)] == word:
                    cache[i] = cache[i] or dfs(i + len(word))
            return cache[i]
        return dfs(0)

                    
                    