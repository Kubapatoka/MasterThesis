# Accuracy summary (1 * n^3 (elimination incomplete))

Accuracy = share of runs with `is_found == 1` (hypothesis confirmed by exact CE search).

## associativity

Source: `connectivity_merged.csv` — N = 44

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 79.5% | 35 | 44 |
| Approximate advice | 100.0% | 44 | 44 |
| Approximate random check | 86.4% | 38 | 44 |
| Approximate counting heuristic | 97.7% | 43 | 44 |

### By state bins

**States 40-70** (N=29)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 79.3% | 23 | 29 |
| Approximate advice | 100.0% | 29 | 29 |
| Approximate random check | 89.7% | 26 | 29 |
| Approximate counting heuristic | 100.0% | 29 | 29 |

**States 71-100** (N=15)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 80.0% | 12 | 15 |
| Approximate advice | 100.0% | 15 | 15 |
| Approximate random check | 80.0% | 12 | 15 |
| Approximate counting heuristic | 93.3% | 14 | 15 |

## distributivity

Source: `distributivity_merged.csv` — N = 43

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 46.5% | 20 | 43 |
| Approximate advice | 69.8% | 30 | 43 |
| Approximate random check | 62.8% | 27 | 43 |
| Approximate counting heuristic | 74.4% | 32 | 43 |

### By state bins

**States 40-66** (N=29)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 44.8% | 13 | 29 |
| Approximate advice | 69.0% | 20 | 29 |
| Approximate random check | 55.2% | 16 | 29 |
| Approximate counting heuristic | 75.9% | 22 | 29 |

**States 67-92** (N=14)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 50.0% | 7 | 14 |
| Approximate advice | 71.4% | 10 | 14 |
| Approximate random check | 78.6% | 11 | 14 |
| Approximate counting heuristic | 71.4% | 10 | 14 |

## elimination

Source: `elimination_merged.csv` — N = 5

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 0.0% | 0 | 5 |
| Approximate advice | 100.0% | 5 | 5 |
| Approximate random check | 40.0% | 2 | 5 |
| Approximate counting heuristic | 100.0% | 5 | 5 |

### By state bins

**States 45-64** (N=4)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 0.0% | 0 | 4 |
| Approximate advice | 100.0% | 4 | 4 |
| Approximate random check | 50.0% | 2 | 4 |
| Approximate counting heuristic | 100.0% | 4 | 4 |

**States 65-84** (N=1)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 0.0% | 0 | 1 |
| Approximate advice | 100.0% | 1 | 1 |
| Approximate random check | 0.0% | 0 | 1 |
| Approximate counting heuristic | 100.0% | 1 | 1 |

