class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = dict()
        for idx , value in enumerate(nums):
            if value*2 == target and mapping.get(value,0):
                return [mapping.get(value,0)-1,idx]
            if mapping.get(value,0):
                pass
            else:
                mapping[value] = idx + 1
            if mapping.get(target - value,0) and mapping[value]!=mapping[target-value]:
                return [mapping[target-value]-1, mapping[value]-1]
                
            