class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        i = 0
        j = len(height) - 1
        left_max = 0
        right_max = 0

        while i < j:
            if height[i] < height[j]:
                left_max = max(left_max, height[i])
                res += left_max - height[i]
                i += 1
            else:
                right_max = max(right_max, height[j])
                res += right_max - height[j]
                j -= 1
        return res 

        