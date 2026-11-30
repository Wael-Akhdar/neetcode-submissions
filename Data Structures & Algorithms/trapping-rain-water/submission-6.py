class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        i = 0
        j = len(height) - 1
        max_height = 0
        max_height2 = 0

        while i + 1 < j:
            while i + 1 < len(height) and height[i+1] < height[i]:
                max_height = max(height[i], max_height)
                res += max_height - (height[i+1])
                i += 1
            while i + 1 < j  and height[j-1] < height[j]:
                max_height2 = max(height[j], max_height2)
                res += max_height2 - (height[j-1])
                j -= 1
                continue
            i += 1
            j -= 1
        return res 

        