class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        my_counter = {}
        for i in nums:
            if i not in my_counter:
                my_counter[i] = 0

            my_counter[i] += 1

        length = len(nums) + 1
        bucket = [[] for _ in range(length)]
        for i, j in my_counter.items():
            bucket[j].append(i)

        top_k = []
        while len(top_k) < k and length > 0:
            if bucket[length - 1] != 0:
                for i in bucket[length - 1]:
                    top_k.append(i)
            
            length -= 1

        return top_k