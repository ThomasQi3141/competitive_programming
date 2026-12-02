#include <fstream>
#include <iostream>
using namespace std;

#if defined(LOCAL) || defined(DEBUG)
#include "dbg.h"
#else
#define dbg(...) ((void)0)
#endif

using ll = long long;
using pll = pair<ll, ll>;

int main() {
	ifstream inFile{"day02.in"};
	string waypoints = "roygbv";
	ll result = 0;
	string program;
	getline(inFile, program);
	ll prev_index = 0;
	for (char c : program) {
		ll idx = waypoints.find(c);
		if (idx <= prev_index) {
			result += 6;
		}
		result += idx - prev_index;
		prev_index = idx;
	}
	cout << result << endl;
	inFile.close();
}
