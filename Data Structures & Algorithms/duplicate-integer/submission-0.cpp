class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_map<int,int> dupes;
        for (auto & element : nums) {
            if(dupes.find(element)!=dupes.end())
                return true;
            else
                dupes[element]++;
        }
        return false;
    }
};
