class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for i in strs:
            anagrams[tuple(sorted(i))].append(i)
        ans = []
        for key, values in anagrams.items():
            ans.append(values)
        
        return ans
