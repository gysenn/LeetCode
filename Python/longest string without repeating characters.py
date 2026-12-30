class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen=set()
        largest=0
        start=0

        for end in range(len(s)):
            while s[end] in seen:
                seen.remove(s[start])
                start+=1
            seen.add(s[end])
            largest=max(largest,end-start+1)

        return largest

result=Solution()
print(result.lengthOfLongestSubstring("abcabcbb"))