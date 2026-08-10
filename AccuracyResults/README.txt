Accuracy experiment results (budget 0.5 · n^5)
=============================================

Approximation budget per equivalence query:
  tries = round(0.5 * n^5)
  n     = number of states of the target tree automaton

State ranges (computability cap vs older OfficialResults):
  Associativity (Connectivity): tree automata states in [12, 25]
  Distributivity:               tree automata states in [12, 25]
  Elimination:                  tree automata states in [12, 25]

Random trees for approximate EQ: max depth 100 (same order as blind-teacher calibration).

Target sample size: ~40 rows per TRS rule (8 batches x 5 cases).

Token metric:
  membership_tokens count DAG size after dagify_bottom_up on each membership query.

Approximate variants (columns * is_found):
  1. Approximate
  2. Approximate advice
  3. Approximate random check
  4. Approximate counting heuristic

Advice / TRS rules:
  Connectivity  -> associativity
  Distributivity -> distributivity g(f(T1,T2)) = f(g(T1),g(T2))
  Elimination   -> f1(g1(T1), g1(T2)) -> T1

Layout:
  raw/       timestamped CSVs from LstarDTFA_accuracy.exe
  merged/    one CSV per rule (via merge_accuracy_csv.py)
  analysis/  accuracy tables (analyze_accuracy.py)

Build / run (from repo):
  cd Kod/LstarDTFA
  g++ -std=c++20 -O2 -o LstarDTFA_accuracy.exe LstarDTFA.cpp
  # CWD may be Kod/LstarDTFA; results resolve to repo AccuracyResults/raw
  .\LstarDTFA_accuracy.exe

Then:
  python AccuracyResults/merge_accuracy_csv.py
  python AccuracyResults/analysis/analyze_accuracy.py
