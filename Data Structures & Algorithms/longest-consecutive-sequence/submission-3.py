class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0:
            return 0

        num_set = set(nums)
        longest = 1

        for i in range(len(nums)):
            curr_num = nums[i]
            curr_len = 1
            if nums[i] - 1 not in  num_set:
                for j in range(len(nums)):
                    if curr_num + 1 in num_set:
                        curr_len += 1
                        curr_num = curr_num + 1

            if curr_len > longest:
                longest = curr_len

        return longest

                    
