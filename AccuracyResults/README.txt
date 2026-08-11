AccuracyResults/
  budget_0.5_n5/   — budget 0.5 * n^5, states typically [12,25]
  budget_0.1_n4/   — budget 0.1 * n^4, states [30,80]
  budget_1_n3/     — budget 1 * n^3,   states [40,100]
  merge_accuracy_csv.py
  analyze_accuracy.py
  run_until_target.ps1

Examples:
  python AccuracyResults/merge_accuracy_csv.py --budget budget_0.5_n5
  python AccuracyResults/analyze_accuracy.py --budget budget_0.5_n5 --title "0.5 * n^5"
  python AccuracyResults/merge_accuracy_csv.py --budget budget_0.1_n4
  python AccuracyResults/analyze_accuracy.py --budget budget_0.1_n4 --title "0.1 * n^4"
  python AccuracyResults/merge_accuracy_csv.py --budget budget_1_n3
  python AccuracyResults/analyze_accuracy.py --budget budget_1_n3 --title "1 * n^3"
