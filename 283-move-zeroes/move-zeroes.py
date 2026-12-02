class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None
        """

        for x in range(len(nums)):
            for y in range(x + 1, len(nums)):
                if nums[x] == 0 and nums[y] != 0:
                    nums[x], nums[y] = nums[y], nums[x]
                    break
                     
