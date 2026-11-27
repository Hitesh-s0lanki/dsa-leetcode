#include <iostream>

using namespace std;

class Solution {
public:
    int dp[10001][1501];

    int solve(int n, int budget, int minPrice, vector<vector<int>> &items, vector<int> &copies) {
        if (n == 0)
            return budget / minPrice;

        int take = 0;
        int price = items[n - 1][1];

        if (price <= budget)
            take = 1 + copies[n - 1] + solve(n - 1, budget - price, minPrice, items, copies);

        int skip = solve(n - 1, budget, minPrice, items, copies);

        return max(take, skip);
    }

    int solveMemo(int n, int budget, int minPrice, vector<vector<int>> &items, vector<int> &copies) {
        if (n == 0)
            return budget / minPrice;

        if (dp[n][budget] != -1)
            return dp[n][budget];

        int take = 0;
        int price = items[n - 1][1];

        if (price <= budget)
            take = 1 + copies[n - 1] + solveMemo(n - 1, budget - price, minPrice, items, copies);

        int skip = solveMemo(n - 1, budget, minPrice, items, copies);

        return dp[n][budget] = max(take, skip);
    }

    int maximumSaleItems(vector<vector<int>> &items, int budget) {
        int n = items.size();

        vector<int> copies(n, 0);
        int minPrice = INT_MAX;

        for (int i = 0; i < n; i++) {
            minPrice = min(minPrice, items[i][1]);

            int cpy = 0;
            for (int j = 0; j < n; j++) {
                if (i == j)
                    continue;

                if (items[j][0] % items[i][0] == 0)
                    cpy++;
            }
            copies[i] = cpy;
        }

        // return solve(n, budget, minPrice, items, copies);
        // memset(dp, -1, sizeof(dp));
        // return solveMemo(n, budget, minPrice, items, copies);

        vector<vector<int>> dp(n + 1, vector<int>(budget + 1, 0));

        // for the base case
        for (int b = 0; b <= budget; b++)
            dp[0][b] = b / minPrice;

        for (int i = 1; i <= n; i++) {
            for (int b = 0; b <= budget; b++) {
                int price = items[i - 1][1];
                int take = 0;

                if (price <= b)
                    take = 1 + copies[i - 1] + dp[i - 1][b - price];

                int skip = dp[i - 1][b];

                dp[i][b] = max(take, skip);
            }
        }

        return dp[n][budget];
    }
};

int main() {
    return 0;
}