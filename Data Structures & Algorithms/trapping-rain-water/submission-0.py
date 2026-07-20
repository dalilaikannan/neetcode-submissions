class Solution:
    def trap(self, height: List[int]) -> int:
        ans_list = [0] * len(height)
        left_list = []

        max_left = 0
        for i in range(len(height)):
            left_list.append(max_left)
            max_left = max(max_left, height[i])
        
        max_right = 0
        for i in range(len(height)-1, -1, -1):
            ans_list[i] = max(0, min(left_list[i], max_right) - height[i])
            max_right = max(max_right, height[i])
        
        return sum(ans_list)