class Solution:
    def isPalindrome(self, s: str) -> bool:

        chrs = []
        for c in s:
            if c.isalnum():
                chrs.append(c.lower())

        i = 0
        j = len(chrs) - 1

        while i < j:
            if chrs[i] != chrs[j]:
                return False
            i += 1
            j -= 1

        return True