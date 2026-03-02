class Solution:
    def trap(self, height: List[int]) -> int:  #define the function to calculate trapped rain water
        ans = pre_max = suf_max = 0 #initialize variables
        left, right = 0, len(height) - 1  #Two-pointer initialization
        while left < right: #loop until the two pointers meet
            pre_max = max(pre_max, height[left]) #update the maximum height from the left
            suf_max = max(suf_max, height[right]) #update the maximum height from the right
            if pre_max < suf_max:  #decide which pointer to move based on the maximum heights
                ans += pre_max - height[left] #calculate trapped water at left pointer
                left += 1 #move left pointer to the right
            else:
                ans += suf_max - height[right] #calculate trapped water at right pointer
                right -= 1 #move right pointer to the left
        return ans #return the total trapped water