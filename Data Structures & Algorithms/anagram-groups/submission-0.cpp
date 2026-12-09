class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string,vector<string>> umap;
        for(auto x : strs){
            string y = x;
            sort(y.begin(),y.end());
            umap[y].push_back(x);
        }

        vector<vector<string>> ans;
        for (auto i = umap.begin(); i != umap.end(); i++){
            ans.push_back(i->second);
        }
        return ans;
    }
};
