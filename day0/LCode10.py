class Solution:
    def maxArea(self, height: list[int]) -> int: #Two-pointer technique to find the maximum area
        left, right = 0, len(height) - 1
        max_area = 0

        while left < right:
            width = right - left #calculate the width between the two pointers
            current_area = min(height[left], height[right]) * width #calculate the area formed by the lines at left and right pointers
            max_area = max(max_area, current_area) #update max_area if current_area is larger

            if height[left] < height[right]: #move the pointer pointing to the shorter line
                left += 1
            else:
                right -= 1

        return max_area