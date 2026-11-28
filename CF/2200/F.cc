#include <bits/stdc++.h>
using namespace std;

#if defined(LOCAL) || defined(DEBUG)
#include "dbg.h"
#else
#define dbg(...) ((void)0)
#endif

using ll = long long;
using pll = pair<ll, ll>;
const ll INF = 1e18;
const ll MOD = 1e9 + 7;

void solve() {
	// sort Bessie's particles based on reactivity decreasing
	// process left to right, keep top k each time (heap), k = current
	// reactivity? keep track of the max energy w/ reactivity >= x
	// max_partial[x] = max sum(energy) where each particle has reactivity >= x,
	// with at most x particles
	// then, calculate max energy using one each from the shop
	// -> then, calculate max possible using NONE from the shop
	int n, m;
	cin >> n >> m;
	// {energy, reactivity}
	vector<pll> bessie_particles(n);
	for (auto &[x, y] : bessie_particles) {
		cin >> x >> y;
	}
	// sort in inc order by 2nd element
	sort(bessie_particles.begin(), bessie_particles.end(),
		 [](pll &a, pll &b) { return a.second < b.second; });

	vector<pll> shop_particles(m);
	for (auto &[x, y] : shop_particles) {
		cin >> x >> y;
	}
	vector<ll> max_partial(n + 1);
	ll max_without_purchase = 0;
	auto particle_comp = [](pll a, pll b) {
		return make_pair(-a.first, a.second) < make_pair(-b.first, b.second);
	};
	priority_queue<pll, vector<pll>, decltype(particle_comp)> min_heap;
	ll current_energy = 0;
	ll pos = n - 1; // can't use size_t for this, because pos >= 0 check-> wraps
	dbg(bessie_particles);
	// NOTE: can't do i >= 0; --i on size_t! -> when i == 0, --i runs but wraps
	for (ll i = n; i >= 0; --i) {
		while (pos >= 0 && bessie_particles[pos].second >= i) {
			min_heap.emplace(bessie_particles[pos]);
			current_energy += bessie_particles[pos].first;
			--pos;
		}
		dbg(i);
		dbg(min_heap);
		dbg(pos);
		while (min_heap.size() > i + 1) {
			current_energy -= min_heap.top().first;
			min_heap.pop();
		}
		max_without_purchase = max(max_without_purchase, current_energy);
		// now account for the case where we NEED to buy a particle, so the size
		// needs to be > i
		if (min_heap.size() > i) {
			current_energy -= min_heap.top().first;
			min_heap.pop();
		}
		max_partial[i] = current_energy;
	}
	// now that you can pair something w/ reactivity r with any max_partial[x]
	// s.t. x <= r
	// -> just do prefix sum!
	dbg(max_without_purchase);
	dbg(max_partial);
	for (ll i = 1; i <= n; ++i) {
		max_partial[i] = max(max_partial[i], max_partial[i - 1]);
	}
	// NOTE: a particle of reactivity r can also go with a SMALLER group!!
	for (auto [e, r] : shop_particles) {
		cout << max(max_without_purchase, max_partial[r] + e) << " ";
	}
	cout << endl;
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int t = 1;
	cin >> t; // Keep in for codeforces
	while (t--) {
		solve();
	}
	return 0;
}
