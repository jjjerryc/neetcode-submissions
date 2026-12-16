class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left, best, window = 0, 0, set()

        for string in s:

            while string in window:
                window.remove(s[left])
                left += 1
            
            window.add(string)
            best = max(best, len(window))

        return best

