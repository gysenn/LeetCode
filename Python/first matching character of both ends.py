# First Matching Character From Both Ends
class Solution(object):
    def firstMatchingIndex(self, s):
        for i in range(len(s)//2+1):
            if s[i]==s[len(s)-i-1]:
                return 1
        return -1
solution=Solution()
print(solution.firstMatchingIndex("abcacbd"))
        