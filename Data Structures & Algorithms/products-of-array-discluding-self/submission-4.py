class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # first thoughts: iterate through, using i as the index not multiplied
        # amended thoughts (thought it was summation)
        # divide by nums[i]
        # shallow copy and remove?
        
        left = [1] * len(nums)
        right = [1] * len(nums)

        for i in range(1, len(nums)):
            left[i] = left[i-1] * nums[i-1]

        for i in range(len(nums)-2, -1, -1):
            right[i] = right[i+1] * nums[i+1]

        ans = []
        for i in range(len(nums)):
            ans.append(left[i] * right[i])

        return ans