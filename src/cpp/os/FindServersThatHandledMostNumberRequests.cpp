#include <iostream>
#include <set>

using namespace std;

class Solution {
public:
    typedef pair<int, int> P;
    vector<int> busiestServers(int k, vector<int> &arrival, vector<int> &load) {
        set<int> available_servers;

        for (int i = 0; i < k; i++)
            available_servers.insert(i);  // k * log(k)

        priority_queue<P, vector<P>, greater<P>> busy_servers;
        vector<int> count_requests(k, 0);

        for (int i = 0; i < arrival.size(); i++) {
            int time = arrival[i];

            // move the busy server -> to free Server if task done
            while (!busy_servers.empty() && busy_servers.top().first <= time) {
                int server = busy_servers.top().second;
                busy_servers.pop();
                available_servers.insert(server);
            }

            // as per the algorithm
            int target = i % k;

            if (available_servers.empty())
                continue;

            auto it = available_servers.lower_bound(target);

            if (it == available_servers.end())
                it = available_servers.begin();

            int target_server = *it;

            available_servers.erase(it);
            busy_servers.push({time + load[i], target_server});
            count_requests[target_server]++;
        }

        int max_request = *max_element(begin(count_requests), end(count_requests));  // O(K)

        vector<int> result;
        for (int i = 0; i < k; i++) {
            if (count_requests[i] == max_request)
                result.push_back(i);
        }

        return result;
    }
};

int main() {
    return 0;
}