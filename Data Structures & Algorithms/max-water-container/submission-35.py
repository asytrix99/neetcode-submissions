class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        biggest = 0

        while l < r:
            width = r - l
            curArea = min(heights[l], heights[r]) * width
            biggest = max(biggest, curArea)
            # since max height you can go is limited by shorter side
            # might as well advance the shorter side regardless
            # e.g. even if increase by 1, width also decrease by 1, 
            # thus width decrease implicitly considered
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return biggest

