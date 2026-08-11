Accuracy experiment results — budget 0.1 * n^4
==============================================

Approximation budget per equivalence query:
  tries = round(0.1 * n^4)
  n     = number of states of the target tree automaton

Folder tag: budget_0.1_n4

State ranges (larger automata than the 0.5*n^5 suite):
  Associativity / Distributivity / Elimination: tree automata states in [30, 80]
  (n=80 => ~4.1e6 random membership checks per approximate EQ)

Random trees for approximate EQ: max depth 100
Token metric: DAG size after dagify_bottom_up

Sibling archive:
  AccuracyResults/budget_0.5_n5/  — previous suite with budget 0.5 * n^5, states [12,25]

Layout:
  raw/       timestamped CSVs from LstarDTFA_accuracy.exe
  merged/    one CSV per rule
  analysis/  accuracy_summary.md / .csv

Run:
  cd Kod/LstarDTFA
  g++ -std=c++20 -O2 -o LstarDTFA_accuracy.exe LstarDTFA.cpp
  powershell -File ..\..\AccuracyResults\run_until_target.ps1 -TargetRows 40 -Budget budget_0.1_n4
