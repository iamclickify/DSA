class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = 0
        j = len(nums) - 1
        k = 0
        while(k <= j):
            if(nums[k] == 0):
                temp = nums[i]
                nums[i] = nums[k]
                nums[k] = temp

                i = i + 1
                k = k + 1
            elif(nums[k] == 1):
                k = k + 1
            else:
                temp = nums[j]
                nums[j] = nums[k]
                nums[k] = temp

                j = j - 1 