from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = defaultdict(list)
        
        for i in strs:
            zeros = [0]*26
            for j in i:
                zeros[ord(j) - ord('a')] += 1
            ord_tuple = tuple(zeros)

            groups[ord_tuple].append(i)

        return [i for i in groups.values()]