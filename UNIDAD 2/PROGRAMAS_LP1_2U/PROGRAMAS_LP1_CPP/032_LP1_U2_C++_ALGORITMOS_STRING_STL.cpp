#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string s = "banana";

    cout << count(s.begin(), s.end(), 'a') << endl;
    // 3

    reverse(s.begin(), s.end());
    cout << s << endl;
    // "ananab"

    transform(s.begin(), s.end(), s.begin(), ::toupper);
    cout << s << endl;
    // "ANANAB"

    sort(s.begin(), s.end());
    cout << s << endl;
    // "AAABNN"

    return 0;
}
