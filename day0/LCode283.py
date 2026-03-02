class Solution:
    def moveZeroes(self, nums: list[int]) -> None: 
 
         zero_pos = 0  # create a pointer for the position of the next non-zero element

         for x in nums:
              if x:
                  nums[zero_pos] = x #put x into zero_pos
                  zero_pos += 1

      
         for i in range(zero_pos, len(nums)): # fill the rest of the array with zeros
            nums[i] = 0