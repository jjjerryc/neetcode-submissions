from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        size = len(s1)
        s1_d = Counter(s1)

        for i in range(len(s2) - size + 1):
            if Counter(s2[i:i+size]) == s1_d:
                return True

        return False