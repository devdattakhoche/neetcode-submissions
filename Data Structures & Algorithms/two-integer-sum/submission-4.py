class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_map = {}

        for idx, value in enumerate(nums):
            k = target - value
            if idx_map.get(k, -1) >= 0:
                return [idx_map[k],idx]    
            idx_map[value] = idx      

