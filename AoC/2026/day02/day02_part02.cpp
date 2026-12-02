#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
using namespace std;

#if defined(LOCAL) || defined(DEBUG)
#include "dbg.h"
#else
#define dbg(...) ((void)0)
#endif

using ll = long long;
using pll = pair<ll, ll>;

ll get_dist(char current, char next) {
	string waypoints = "roygbv";
	ll current_index = waypoints.find(current);
	ll next_index = waypoints.find(next);
	ll result = 0;
	if (next_index <= current_index) {
		result += 6;
	}
	result += next_index - current_index;
	return result;
}

int main() {
	ifstream inFile{"day02.in"};
	ll result = 0;
	string program;
	getline(inFile, program);
	// group the colours, then maximize the sum of the dist between groups
	// always start at r, just greedy to find the max dist each time
	unordered_map<char, ll> char_counts;
	for (char c : program) {
		char_counts[c]++;
	}
	char current_char = 'r';
	while (!char_counts.empty()) {
		auto [next_char, next_char_count] = *max_element(
			char_counts.cbegin(), char_counts.cend(), [&](auto a, auto b) {
				return get_dist(current_char, a.first) <
					   get_dist(current_char, b.first);
			});
		result += get_dist(current_char, next_char);
		result += (next_char_count - 1) * 6;
		current_char = next_char;
		char_counts.erase(next_char);
	}
	cout << result << endl;
	inFile.close();
}
