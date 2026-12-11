class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        my_counter = {}
        for i in nums:
            if i not in my_counter:
                my_counter[i] = 0

            my_counter[i] += 1

        bucket = [[] for _ in range(len(nums) + 1)]
        for num, freq in my_counter.items():
            bucket[freq].append(num)

        top_k = []
        for freq in range(len(nums), 0, -1):
            for num in bucket[freq]:
                top_k.append(num)

                if len(top_k) == k:
                    return top_k