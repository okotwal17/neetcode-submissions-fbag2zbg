class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxLen, maxString = float("-inf"), (-1, -1)
        for i in range(len(s)):
            #Odd length
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > maxLen:
                    maxLen = r - l + 1
                    maxString = (l, r)
                l -= 1
                r += 1
            #Even length
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > maxLen:
                    maxLen = r - l + 1
                    maxString = (l, r)
                l -=1 
                r += 1
        return s[maxString[0]:maxString[1] + 1]