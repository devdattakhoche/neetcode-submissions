

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = {}
        for element in nums:
            if freq.get(element,False):
                return True
            freq[element]=True
        return False




        