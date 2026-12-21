class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<pair<int,int>> sorted;
        for(int i = 0; i < nums.size(); i++) {
            sorted.push_back({nums[i], i});
        }

        sort(sorted.begin(), sorted.end());

        int i = 0, j = nums.size() - 1;
        while(i < j) {
            int cur = sorted[i].first + sorted[j].first;
            if (cur == target) {
                return {min(sorted[i].second, sorted[j].second),   
                        max(sorted[i].second, sorted[j].second)};
            } else if (cur < target) {
                i++;
            } else {
                j--;
            }
            
        }

        return {};
    }
};
