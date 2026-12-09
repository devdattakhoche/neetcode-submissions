class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0)+1
        ans=[]
        for key,value in freq.items():
            ans.append((value,key))

        ans = sorted(ans,key=lambda x : x[0], reverse=True)
        ans_final=[]
        for i in range(k):
            ans_final.append(ans[i][1])
        print(ans)
        
        return ans_final
