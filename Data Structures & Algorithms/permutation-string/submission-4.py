from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        s1_size, s2_size = len(s1), len(s2)

        s1_freq = [0]*26
        window = [0]*26

        if s2_size < s1_size:
            return False

        for i in range(len(s1)):
            s1_freq[ord(s1[i]) - ord('a')] += 1
            window[ord(s2[i]) - ord('a')] += 1

        for i in range(s2_size - s1_size + 1):
            if s1_freq == window:
                return True

            if i < s2_size - s1_size:
                window[ord(s2[i]) - ord('a')] -= 1
                window[ord(s2[i+s1_size]) - ord('a')] += 1

        return False