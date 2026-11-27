#include <iostream>

using namespace std;

class Solution {
public:
    int dp[100001];

    int solve(int i, vector<int> &costs, int n) {
        // Base case
        if (i == n)
            return 0;

        int cost = INT_MAX;

        for (int j = 1; j <= 3; j++) {
            int nextStep = i + j;

            if (nextStep <= n)
                cost = min(cost, (costs[nextStep - 1] + j * j) + solve(nextStep, costs, n));
        }

        return cost == INT_MAX ? 0 : cost;
    }

    int solveMem(int i, vector<int> &costs, int n) {
        // Base case
        if (i == n)
            return dp[i] = 0;

        if (dp[i] != -1)
            return dp[i];

        int cost = INT_MAX;

        for (int j = 1; j <= 3; j++) {
            int nextStep = i + j;

            if (nextStep <= n)
                cost = min(cost, (costs[nextStep - 1] + j * j) + solve(nextStep, costs, n));
        }

        return dp[i] = cost == INT_MAX ? 0 : cost;
    }

    int climbStairs(int n, vector<int> &costs) {
        // return solve(0, costs, n);

        // memset(dp, -1, sizeof(dp));
        // return solveMem(0, costs, n);

        vector<int> dp(n + 1, 0);

        for (int i = n - 1; i >= 0; i--) {
            int cost = INT_MAX;

            for (int j = 1; j <= 3; j++) {
                int nextStep = i + j;

                if (nextStep <= n)
                    cost = min(cost, (costs[nextStep - 1] + j * j) + dp[nextStep]);
            }

            dp[i] = cost;
        }

        return dp[0];
    }
};

int main() {
    vector<int> costs = {1, 2, 3, 4};

    Solution solution;
    cout << solution.climbStairs(4, costs);

    return 0;
}