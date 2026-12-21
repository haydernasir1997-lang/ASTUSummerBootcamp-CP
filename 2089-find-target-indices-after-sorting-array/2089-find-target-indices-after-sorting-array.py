class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        ans = []
        if target not in nums:
            return ans
        else:
            count = 0
            for i in range(len(nums)):
                if count > 0 and nums[i] != target:
                    break
                elif nums[i] == target:
                    ans.append(i)
                    count += 1
            return ans

        