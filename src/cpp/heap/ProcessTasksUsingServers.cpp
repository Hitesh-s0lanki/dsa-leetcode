#include <iostream>
#include <queue>
#include <vector>

using namespace std;

class Solution {
public:
    typedef pair<int, int> P;         // wt, idx
    typedef tuple<long, int, int> T;  // finishTime, wt, idx

    vector<int> assignTasks(vector<int> &servers, vector<int> &tasks) {
        int n = servers.size();
        int m = tasks.size();

        priority_queue<P, vector<P>, greater<P>> freeServers;
        priority_queue<T, vector<T>, greater<T>> busyServers;

        for (int i = 0; i < n; i++)
            freeServers.push({servers[i], i});  // {weight, idx}

        vector<int> result(m);

        for (int i = 0; i < m; i++) {
            // Busy Server  -> Free Server
            while (!busyServers.empty() && get<0>(busyServers.top()) <= i) {
                auto [finTime, wt, idx] = busyServers.top();
                busyServers.pop();
                freeServers.push({wt, idx});
            }

            if (freeServers.empty()) {
                auto [finTime, wt, idx] = busyServers.top();
                busyServers.pop();
                result[i] = idx;
                busyServers.push({finTime + tasks[i], wt, idx});
            } else {  // Free Servers ---> Busy Server //(all servers move to busy for all tasks)
                auto [wt, idx] = freeServers.top();
                freeServers.pop();
                result[i] = idx;
                busyServers.push({i + tasks[i], wt, idx});
            }
        }

        return result;
    }
};

int main() {
    vector<int> servers = {3, 3, 2};
    vector<int> tasks = {1, 2, 3, 2, 1, 2};

    Solution solution;
    vector<int> result = solution.assignTasks(servers, tasks);

    cout << "[";
    for (size_t i = 0; i < result.size(); ++i) {
        if (i > 0)
            cout << ",";
        cout << result[i];
    }
    cout << "]\n";

    return 0;
}
