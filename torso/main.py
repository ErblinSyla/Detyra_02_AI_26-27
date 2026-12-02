import sys, json, time, random
from graph import load, random_graph
from evaluate import evaluate
from search import min_degree_order, hill_climbing, simulated_annealing
from pareto import candidates, pareto, hypervolume, select

def front_of(runs, n):
    pts = []
    for order, sw in runs: pts += candidates(order, sw)
    return pareto(pts)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else None
    iters = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
    n, adj = load(path) if path else random_graph(300, 700, 0)
    m = sum(map(len, adj)) // 2
    print(f"Grafi: n={n}, m={m}")
    start = min_degree_order(n, adj)
    rnd = list(range(n)); random.Random(0).shuffle(rnd)
    results = {}
    for name, order in [("Random", rnd), ("MinDegree", start)]:
        a, sw = evaluate(order, adj); results[name] = (order, sw)
    for name, fn in [("HillClimbing", hill_climbing), ("SimAnnealing", simulated_annealing)]:
        t = time.time()
        order, a, sw = fn(start, adj, iters, seed=1)
        results[name] = (order, sw); print(f"{name}: {iters} iteracione, {time.time() - t:.1f}s")
    print(f"\n{'Metoda':14}{'area':>9}{'HV':>10}{'gjerësia (t=0)':>16}{'|fronti|':>10}")
    for name, (order, sw) in results.items():
        fr = front_of([(order, sw)], n)
        print(f"{name:14}{sum(min(w, 501) for w in sw):>9}{hypervolume(fr, n + 1):>10}{sw[0]:>16}{len(fr):>10}")
    allfront = pareto(sum((candidates(o, sw) for o, sw in results.values()), []))
    chosen = select(allfront, 20)
    print(f"\nFronti i bashkuar: {len(allfront)} pika, zgjedhur {len(chosen)} (kufiri i konkursit: 20)")
    print(" t (prerja) | madhësia torso n-t | gjerësia")
    for t, w, _ in chosen: print(f"{t:11} | {n - t:18} | {w}")
    sub = [{"decisionVector": o + [t], "problem": "small-graph", "challenge": "spoc-3-torso-decompositions"}
           for t, w, o in chosen]
    json.dump(sub, open("submission.json", "w")); print("Dërgesa u ruajt te submission.json")