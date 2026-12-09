class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mapping = {}
        for idx, value in enumerate(nums):
            complement = target - value
            if complement in mapping:
                return [mapping[complement], idx]
            mapping[value] = idx
