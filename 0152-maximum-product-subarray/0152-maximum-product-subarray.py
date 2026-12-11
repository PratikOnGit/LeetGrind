class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res= nums[0]
        max_pr = nums[0]
        min_pr = nums[0]

        for i in range(1,len(nums)):

            choice_1 = nums[i]
            choice_2 = nums[i] * max_pr
            choice_3 = nums[i] * min_pr 

            max_pr = max(choice_1,max(choice_2,choice_3))
            min_pr = min(choice_1,min(choice_2,choice_3))

            res = max(res , max(max_pr , min_pr))

        return res