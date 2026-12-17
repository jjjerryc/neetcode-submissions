class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        left = best = 0
        window = {}

        for right, char in enumerate(s):
            if char in window:
                window[char] += 1
            else:
                window[char] = 1
            
            while right - left + 1 - max(window.values()) > k:
                window[s[left]] -= 1
                if window[s[left]] == 0:
                    del window[s[left]]
                left += 1
                
                

            best = max(best, right - left + 1)

        return best