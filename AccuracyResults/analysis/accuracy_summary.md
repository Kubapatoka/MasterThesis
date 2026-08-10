# Accuracy summary (budget 0.5 * n^5)

Accuracy = share of runs with `is_found == 1` (hypothesis confirmed by exact CE search).

## associativity

Source: `connectivity_merged.csv` — N = 42

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 100.0% | 42 | 42 |
| Approximate advice | 92.9% | 39 | 42 |
| Approximate random check | 92.9% | 39 | 42 |
| Approximate counting heuristic | 97.6% | 41 | 42 |

### By state bins

**States 12–18** (N=16)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 100.0% | 16 | 16 |
| Approximate advice | 87.5% | 14 | 16 |
| Approximate random check | 87.5% | 14 | 16 |
| Approximate counting heuristic | 100.0% | 16 | 16 |

**States 19–25** (N=26)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 100.0% | 26 | 26 |
| Approximate advice | 96.2% | 25 | 26 |
| Approximate random check | 96.2% | 25 | 26 |
| Approximate counting heuristic | 96.2% | 25 | 26 |

## distributivity

Source: `distributivity_merged.csv` — N = 41

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 87.8% | 36 | 41 |
| Approximate advice | 90.2% | 37 | 41 |
| Approximate random check | 92.7% | 38 | 41 |
| Approximate counting heuristic | 97.6% | 40 | 41 |

### By state bins

**States 12–18** (N=30)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 86.7% | 26 | 30 |
| Approximate advice | 86.7% | 26 | 30 |
| Approximate random check | 90.0% | 27 | 30 |
| Approximate counting heuristic | 96.7% | 29 | 30 |

**States 19–25** (N=11)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 90.9% | 10 | 11 |
| Approximate advice | 100.0% | 11 | 11 |
| Approximate random check | 100.0% | 11 | 11 |
| Approximate counting heuristic | 100.0% | 11 | 11 |

## elimination

Source: `elimination_merged.csv` — N = 41

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 48.8% | 20 | 41 |
| Approximate advice | 100.0% | 41 | 41 |
| Approximate random check | 82.9% | 34 | 41 |
| Approximate counting heuristic | 100.0% | 41 | 41 |

### By state bins

**States 12–18** (N=18)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 61.1% | 11 | 18 |
| Approximate advice | 100.0% | 18 | 18 |
| Approximate random check | 88.9% | 16 | 18 |
| Approximate counting heuristic | 100.0% | 18 | 18 |

**States 19–25** (N=23)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 39.1% | 9 | 23 |
| Approximate advice | 100.0% | 23 | 23 |
| Approximate random check | 78.3% | 18 | 23 |
| Approximate counting heuristic | 100.0% | 23 | 23 |

