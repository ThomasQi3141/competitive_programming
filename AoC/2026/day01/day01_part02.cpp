#include <algorithm>
#include <fstream>
#include <iostream>
#include <numeric>
#include <queue>
#include <unordered_map>
using namespace std;

#if defined(LOCAL) || defined(DEBUG)
#include "dbg.h"
#else
#define dbg(...) ((void)0)
#endif

using ll = long long;
using pll = pair<ll, ll>;

int main() {
	ifstream inFile{"day01.in"};
	ll tmp;
	unordered_map<ll, ll> idCount;
	while (inFile >> tmp) {
		idCount[tmp]++;
	}
	// <count, id>
	vector<pll> countVector;
	countVector.reserve(idCount.size());
	for (pll tmp : idCount) {
		countVector.emplace_back(tmp);
	}
	// cbegin = constant iterator -> cant use here because nth_element modifies
	// the list
	nth_element(countVector.begin(), countVector.begin() + 2, countVector.end(),
				[](pll a, pll b) { return a.second < b.second; });
	ll result = accumulate(countVector.cbegin(), countVector.cbegin() + 3, 1LL,
						   [](ll acc, pll val) { return acc * val.first; });
	cout << result << endl;
	inFile.close();
}
