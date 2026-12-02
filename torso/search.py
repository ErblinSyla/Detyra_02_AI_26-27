"""Metaheuristika: (1) min-degree greedy, (2) Hill Climbing, (3) Simulated Annealing."""
import math, random, time, heapq
from evaluate import evaluate

def min_degree_order(n, adj):
    """Konstruktive: eliminon gjithmonë vertex-in me shkallë minimale në grafin aktual (me fill-in)."""
    nb = [set(a) for a in adj]
    alive, order = set(range(n)), []
    heap = [(len(nb[v]), v) for v in range(n)]; heapq.heapify(heap)
    while heap:
        d, v = heapq.heappop(heap)
        if v not in alive or d != len(nb[v]): continue
        alive.discard(v); order.append(v)
        N = nb[v]
        for a in N:
            nb[a].discard(v)
            nb[a] |= N - {a}
        for a in N: heapq.heappush(heap, (len(nb[a]), a))
        nb[v] = set()
    return order

def neighbour(order, rng):
    """Fqinjësia: ndërro dy pozicione të afërta (zhvendosje lokale; ndryshim i vogël në π)."""
    o = order[:]
    i = rng.randrange(len(o)); j = min(len(o) - 1, max(0, i + rng.randint(-20, 20)))
    o[i], o[j] = o[j], o[i]
    return o

def hill_climbing(order, adj, iters, seed=0, log=None):
    rng = random.Random(seed)
    best, (a, sw) = order, evaluate(order, adj)
    for it in range(iters):
        cand = neighbour(best, rng)
        ca, csw = evaluate(cand, adj)
        if ca <= a: best, a, sw = cand, ca, csw          # pranon vetëm nëse nuk përkeqësohet
        if log and it % log == 0: print(f"  HC it={it} area={a}")
    return best, a, sw

def simulated_annealing(order, adj, iters, seed=0, T0=None, alpha=None, log=None):
    """Pranon edhe përkeqësime me probabilitet exp(-Δ/T); T zbret gjeometrikisht nga T0 në ~0.01·T0."""
    rng = random.Random(seed)
    cur, (ca, csw) = order, evaluate(order, adj)
    best, ba, bsw = cur, ca, csw
    T0 = T0 or max(1.0, ca * 0.002)
    alpha = alpha or (0.01 ** (1.0 / iters))
    T = T0
    for it in range(iters):
        cand = neighbour(cur, rng)
        na, nsw = evaluate(cand, adj)
        d = na - ca
        if d <= 0 or rng.random() < math.exp(-d / T):
            cur, ca, csw = cand, na, nsw
            if ca < ba: best, ba, bsw = cur, ca, csw
        T *= alpha
        if log and it % log == 0: print(f"  SA it={it} T={T:.2f} cur={ca} best={ba}")
    return best, ba, bsw