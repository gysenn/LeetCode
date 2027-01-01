class Solution:
    def longestPalindrome(self, s):

        if not s:
            return ""

        largest = ""

        for i in range(len(s)):

           
            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(largest):
                    largest = s[left:right + 1]

                left -= 1
                right += 1

           
            left = i
            right = i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(largest):
                    largest = s[left:right + 1]

                left -= 1
                right += 1

        return largest