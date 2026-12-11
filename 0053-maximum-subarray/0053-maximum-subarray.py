class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        curr_sum = nums[0]


        for i in range(1,len(nums)):
            
            choice_1 = nums[i]
            choice_2 = nums[i] + curr_sum
            curr_sum = max(choice_1,choice_2)

            max_sum = max(curr_sum, max_sum)
        
        return max_sum