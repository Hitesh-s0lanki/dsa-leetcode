#include <iostream>
#include <unordered_map>
#include <chrono>
#include <string>
#include <thread>

using namespace std;

// Handles all time-related operations
class TimeProvider {
public:
    static long long now() {
        return chrono::duration_cast<chrono::seconds>(
                   chrono::steady_clock::now().time_since_epoch())
            .count();
    }

    static long long getWindowId(long long windowSize) {
        cout << now() << endl;
        return now() / windowSize;
    }
};

class FixedWindowRateLimiter {
private:
    struct Window {
        int count = 0;
        long long windowId = -1;
    };

    unordered_map<string, Window> users;
    int maxRequests;
    long long windowSize;

public:
    FixedWindowRateLimiter(int limit, int windowSeconds)
        : maxRequests(limit), windowSize(windowSeconds) {}

    bool allowRequest(const string &userId) {
        long long currentWindow =
            TimeProvider::getWindowId(windowSize);

        Window &window = users[userId];

        if (window.windowId != currentWindow) {
            window.windowId = currentWindow;
            window.count = 0;
        }

        if (window.count >= maxRequests)
            return false;

        window.count++;
        return true;
    }
};

int main() {
    FixedWindowRateLimiter limiter(5, 1);

    for (int i = 1; i <= 10; i++) {
        cout << "Request " << i << ": "
             << (limiter.allowRequest("user123")
                     ? "Allowed"
                     : "Rejected")
             << endl;

        // Sleep for 1 seconds
        if (i == 5)
            this_thread::sleep_for(chrono::seconds(1));
    }

    return 0;
}
