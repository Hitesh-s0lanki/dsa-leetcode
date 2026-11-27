#include <iostream>

using namespace std;

class Solution {
public:
    int findTheDistanceValue(vector<int> &arr1, vector<int> &arr2, int d) {
        sort(begin(arr2), end(arr2));

        int cnt = 0;

        int n = arr2.size();

        for (int i = 0; i < arr1.size(); i++) {
            int j = lower_bound(begin(arr2), end(arr2), arr1[i]) - begin(arr2);

            if (j == 0) {
                cnt += (arr2[0] - arr1[i]) > d;
            } else if (j >= n) {
                cnt += (arr1[i] - arr2[n - 1]) > d;
            } else {
                cnt += (arr2[j] - arr1[i] > d) && (arr1[i] - arr2[j - 1] > d);
            }
        }

        return cnt;
    }
};

int main() {
    return 0;
}