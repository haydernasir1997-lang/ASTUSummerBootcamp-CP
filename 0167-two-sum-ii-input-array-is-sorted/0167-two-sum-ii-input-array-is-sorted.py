class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0                    # smallest value
        right = len(numbers) - 1    # largest value

        while left < right:         # never use the same element twice
            current = numbers[left] + numbers[right]

            if current == target:
                return [left + 1, right + 1]   # the answer is 1-indexed
            elif current < target:
                left += 1           # need a bigger sum
            else:
                right -= 1          # need a smaller sum