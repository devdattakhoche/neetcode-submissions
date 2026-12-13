from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)
        sorted_array = []
        for key, value in freqs.items():
            sorted_array.append((value,key))

        sorted_array = sorted(sorted_array, key = lambda ele : ele[0], reverse=True)   

        ans = []
        for i in range(k):
            ans.append(sorted_array[i][1])   
        return ans  