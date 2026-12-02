"""Fronti i Pareto: çifte (π, t) -> (t, gjerësia). Qëllimi: t i vogël (torso i madh) dhe gjerësi e vogël."""

def candidates(order, sw, cap=501):
    """Çdo prerje t e një permutacioni jep një pikë (t, sw[t]). Mbajmë vetëm ato ku sw[t] ndryshon (skajet e shkallëve)."""
    pts, last = [], None
    for t in range(len(sw)):
        if sw[t] != last: pts.append((t, min(sw[t], cap), order)); last = sw[t]
    return pts

def pareto(points):
    """Mban pikat jo të dominuara (t më i vogël dhe w më i vogël janë më të mira)."""
    pts = sorted(points, key=lambda p: (p[0], p[1]))
    front, best_w = [], float("inf")
    for p in pts:
        if p[1] < best_w: front.append(p); best_w = p[1]
    return front

def hypervolume(front, n, cap=501):
    """HV 2D ndaj pikës referuese (n, cap) = bashkimi i drejtkëndëshave [t,n) x [w,cap). Sa më i madh, aq më mirë."""
    f = sorted(front, key=lambda p: p[0]); hv = 0
    for i, (t, w, _) in enumerate(f):
        t_next = f[i + 1][0] if i + 1 < len(f) else n
        hv += (t_next - t) * (cap - w)
    return hv

def select(front, k=20):
    """Zgjedh më së shumti k pika (kufiri i konkursit) duke larguar vazhdimisht atë me kontributin më të vogël te HV."""
    front = front[:]
    n = max(p[0] for p in front) + 1
    while len(front) > k:
        base = hypervolume(front, n + 1)
        drop = min(range(len(front)), key=lambda i: base - hypervolume(front[:i] + front[i + 1:], n + 1))
        front.pop(drop)
    return front