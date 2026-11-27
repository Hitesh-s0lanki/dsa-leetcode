#include <iostream>

using namespace std;

class Solution {
public:
    int numOfSubarrays(vector<int> &arr) {
        int n = arr.size();

        vector<int> prefixSum(n);
        prefixSum[0] = arr[0];

        for (int i = 1; i < n; i++)
            prefixSum[i] = prefixSum[i - 1] + arr[i];

        int evenCnt = 0, oddCnt = 0;
        int result = 0;

        for (int i = 0; i < n; i++) {
            if (prefixSum[i] % 2 != 0) {
                // odd case
                result++;
                // check if there are even sum before
                result += eventCnt;
                oddCnt++;
            } else {
                // even case
                result += oddCnt;
                evenCnt++;
            }
        }

        return result;
    }
};

int main() {
    return 0;
}