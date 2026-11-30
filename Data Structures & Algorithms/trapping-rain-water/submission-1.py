class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        i = 0
        j = len(height) - 1

        while i < j:
            while height[i] + 1 < height[i]:
                res += height[i] - (height[i] + 1)
                i += 1
            while j > i and height[j] - 1 < height[j]:
                res += height[j] - (height[j] - 1)
                j -= 1
        return res 

        