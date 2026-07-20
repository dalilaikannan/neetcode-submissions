class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # first thoughts: hashmap, number as key, freq as value
        # sort by value (freq), then return k-first

        # [2, 2, 3, 3, 3, 5, 1, 5]
        # [2, 3, 5, 1]
        # [2, 3, 2, 1]

        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_freq.keys())[:k] 
        
        # sort the hashmap by values, return k first as an array