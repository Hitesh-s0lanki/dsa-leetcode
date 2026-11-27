#include <iostream>
#include <queue>

using namespace std;

class Solution {
public:
    vector<vector<int>> directions = {
        {1, 0},   // right
        {-1, 0},  // left
        {0, 1},   // up
        {0, -1}   // down
    };

    int bfs(int i, int j, vector<vector<int>> &grid) {
        int m = grid.size();
        int n = grid[0].size();

        int connectedServer = 1;

        grid[i][j] = 0;

        queue<pair<int, int>> path;
        path.push({i, j});

        while (!path.empty()) {
            pair<int, int> front = path.front();
            path.pop();

            for (auto &dir : directions) {
                if (front.first + dir[0] >= 0 && front.first + dir[0] < n && front.second + dir[1] >= 0 && front.second + dir[1] < m) {
                    if (grid[front.first + dir[0]][front.second + dir[1]] == 1) {
                        path.push({front.first + dir[0], front.second + dir[1]});
                        grid[front.first + dir[0]][front.second + dir[1]] = 0;
                        connectedServer++;
                    }
                }
            }
        }

        return connectedServer > 1 ? connectedServer : 0;
    }

    int countServers(vector<vector<int>> &grid) {
        int m = grid.size();
        int n = grid[0].size();

        int result = 0;

        vector<int> rows(m);
        vector<int> cols(n);

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != 0) {
                    rows[i]++;
                    cols[j]++;
                }
            }
        }

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] != 0 && (rows[i] > 1 || cols[j] > 1))
                    result++;
            }
        }

        return result;
    }
};

int main() {
    // vector<vector<int>> grid = {{1, 0}, {0, 1}};
    // vector<vector<int>> grid = {{1, 0, 0, 1, 0}, {0, 0, 0, 0, 0}, {0, 0, 0, 1, 0}};
    vector<vector<int>> grid = {{1, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};

    Solution solution;
    cout << solution.countServers(grid);

    return 0;
}