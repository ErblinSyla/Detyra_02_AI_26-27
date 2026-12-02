# Detyra 2 – Teknikat e Informuara të Kërkimit, SAT, CSP, Metaheuristika

Python 3.8+. Varësi: `pip install -r requirements.txt` (`python-sat`, vetëm për SAT).

## Struktura
```
├── README.md  .gitignore  requirements.txt
├── blocked_queens/  instance.py  heuristics.py  astar.py  main.py
├── sat_seating/     instance.py  encoder.py  main.py
├── killer_sudoku/   model.py  puzzles.py  solver.py  main.py
└── torso/           graph.py  evaluate.py  search.py  pareto.py  main.py
```

## Si ekzekutohet (nga brenda folderit të problemit)
```
cd blocked_queens && python main.py example     # ose: python main.py N k seed | python main.py instanca.lp
cd sat_seating    && python main.py [seed]
cd killer_sudoku  && python main.py [Easy|Hard]
cd torso          && python main.py [data/easy.gr] [iteracione]
```
Të dhënat e Torso: `easy.gr` nga https://github.com/esa/SpOC3 (Challenge 1 Torso Decompositions/data), te `torso/data/`.

## 1. Blocked N-Queens (A*)
- **Problemi:** N mbretëresha në tabelë N×N me disa katrorë të bllokuar; asnjë çift në të njëjtin rresht, kolonë ose diagonale.
- **Modeli:** gjendja = mbretëreshat e vendosura rresht pas rreshti (`placement[r]` = kolona). Initial: bosh. Goal: N mbretëresha.
  Operatori: vendos mbretëreshë në rreshtin tjetër në një kolonë të lirë. g = mbretëresha të vendosura (kosto 1 për hap).
- **Heuristikat:**
  - H1 = N − k (rreshtat e mbetur).
  - H2 = H1, por INF nëse një rresht i mbetur nuk ka katror të lirë (forward checking).
  - H3 = N − k + Σ 1/liri(r), heuristikë informuese që shmang gjendjet e ngushta.
  - **H_adm** (e propozuar) = H2 plus kushti i Hall-it: kolonat e lira të bashkuara duhet të jenë të paktën sa rreshtat e mbetur.
- **Admissibility:** h* = N − k nëse gjendja ka zgjidhje, përndryshe ∞. H1, H2, H_adm nuk e kalojnë kurrë h* (INF vetëm për gjendje pa zgjidhje).
  H3 mbivlerëson (h > N − k), pra nuk është admissible. Kontrolli empirik mbi 300 gjendje: H3 shkel ~115, të tjerat 0.
- **Rezultate (N=10, 10 të bllokuara):** nyje të zgjeruara H1=289, H2=125, H3=455, **H_adm=96**.
  H_adm është admissible dhe më efikasja. H3 është më e keqe: mbivlerësimi e prish sjelljen në thellësi të A*.

## 2. SAT: ulja e mysafirëve
- **Variablat:** x(g,t) = «mysafiri g ulet te tavolina t» (1000 variabla) plus variabla ndihmëse të numëruesit.
- **Klauzolat:** (1) çdo mysafir të paktën një tavolinë, (2) më së shumti një, (3) kapaciteti ≤ 10 (sequential counter),
  (4) çiftet e ndaluara: (¬x(a,t) ∨ ¬x(b,t)), (5) çiftet e detyruara: x(a,t) ↔ x(b,t), (6) gjinia.
- **Gjinia:** 100 mysafirë në 10×10 ⇒ çdo tavolinë ka saktësisht 10. |burra − gra| ≤ 3 ⇔ 4 ≤ gra ≤ 6,
  e koduar si AtMost(6) mbi gratë dhe AtMost(6) mbi burrat.
- **Verifikim:** zgjidhja e Glucose kontrollohet kundrejt kushteve origjinale; kodimi krahasohet me brute-force në 6 instanca të vogla.
- **Madhësia:** 16,780 variabla, 38,510 klauzola.

## 3. Killer Sudoku (CSP)
- **Variablat:** 81 qelizat. **Domain:** {1..9}.
  **Kufizimet:** all-different në rreshta, kolona, kuti; çdo kafaz ka vlera të ndryshme me shumë të dhënë.
- **Zgjidhësi:** backtracking, MRV, forward checking, propagim i kafazeve me kombinime shifrash, hidden singles.
- **Puzzle-t:** Easy dhe Hard, të gjeneruara dhe të verifikuara me zgjidhje të vetme. Puzzle nga sudoku.com shtohet te `puzzles.py`.
- **Rezultate:** Easy 14 nyje, Hard 1,725 nyje (~0.5 s).

## 4. Torso Decompositions (metaheuristika)
- **Problemi (SpOC3):** permutacion π dhe prerje t; torso = n−t elementet e fundit; gjerësia = outdegree maksimal në torso pas lojës së eliminimit.
  Dy objektiva: t sa më i vogël dhe gjerësia sa më e vogël (front Pareto, deri në 20 zgjidhje).
- **Vlerësimi:** `evaluate.py` (bitset). Për një π, `sw[t]` = suffix-max i outdegrees jep gjithë frontin e π-së.
- **Objektivi skalar:** area = Σ_t sw[t] (ekuivalent me hipervëllimin).
- **Algoritmet:** Min-Degree (konstruktiv), Hill Climbing, Simulated Annealing me fqinjësi swap lokale.
- **Rezultate (easy.gr, n=1357, 10,000 iteracione):** HV Random=431,200 (gjerësi 199), MinDegree=653,428 (gjerësi 20), HC=653,433, SA=653,437.
  Përmirësimi mbi greedy-n është i vogël, sepse min-degree është tashmë shumë i fortë për këtë graf.