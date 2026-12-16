class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if not nums or len(nums) == 1:
            return 0
        peak = float("-inf")
        for i in range(len(nums)):
            if i == 0 and nums[i+1] < nums[0]:
                peak = i
            elif i == len(nums) -1 and nums[i-1] < nums[i]:
                peak = max(peak, i)
                continue
            if nums[i-1] < nums[i] > nums[i + 1]:
                peak = max(peak, i)

        return len(nums) - 1 if peak == float("-inf") else peak