class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        ans = []
        for i in range(len(nums)):
            count = 0
            for k in range(len(nums)):
                if nums[i] > nums[k]:
                    count += 1
            ans.append(count)
        return ans

        