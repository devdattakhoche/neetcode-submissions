from collections import defaultdict
class Solution:
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        freq = defaultdict(list)
        ans = []
        for word in strs :
            freq[tuple(sorted(word))].append(word)
        
        for value in freq.values():
            ans.append(value)

        return ans






        