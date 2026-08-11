Accuracy experiment results — budget 1 * n^3
============================================

Approximation budget per equivalence query:
  tries = round(1 * n^3) = n^3
  n     = number of states of the target tree automaton

Folder tag: budget_1_n3

State ranges:
  Associativity / Distributivity: tree automata states in [40, 100]
  Elimination: tree automata states in [40, 70] (capped for runtime; advice CE analysis is costly)
  (n=100 => 1e6 random membership checks per approximate EQ)

Random trees for approximate EQ: max depth 100
Token metric: DAG size after dagify_bottom_up

Sibling archives:
  AccuracyResults/budget_0.5_n5/  — budget 0.5 * n^5, states [12,25]
  AccuracyResults/budget_0.1_n4/  — budget 0.1 * n^4, states [30,80]

Layout:
  raw/       timestamped CSVs
  merged/    one CSV per rule
  analysis/  accuracy_summary.md / .csv
