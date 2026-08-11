# Accuracy summary (budget_0.1_n4)

Accuracy = share of runs with `is_found == 1` (hypothesis confirmed by exact CE search).

## associativity

Source: `connectivity_merged.csv` — N = 43

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 79.1% | 34 | 43 |
| Approximate advice | 97.7% | 42 | 43 |
| Approximate random check | 88.4% | 38 | 43 |
| Approximate counting heuristic | 90.7% | 39 | 43 |

### By state bins

**States 30-55** (N=18)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 77.8% | 14 | 18 |
| Approximate advice | 94.4% | 17 | 18 |
| Approximate random check | 83.3% | 15 | 18 |
| Approximate counting heuristic | 88.9% | 16 | 18 |

**States 56-80** (N=25)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 80.0% | 20 | 25 |
| Approximate advice | 100.0% | 25 | 25 |
| Approximate random check | 92.0% | 23 | 25 |
| Approximate counting heuristic | 92.0% | 23 | 25 |

## distributivity

Source: `distributivity_merged.csv` — N = 43

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 55.8% | 24 | 43 |
| Approximate advice | 76.7% | 33 | 43 |
| Approximate random check | 60.5% | 26 | 43 |
| Approximate counting heuristic | 74.4% | 32 | 43 |

### By state bins

**States 34-55** (N=24)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 62.5% | 15 | 24 |
| Approximate advice | 79.2% | 19 | 24 |
| Approximate random check | 62.5% | 15 | 24 |
| Approximate counting heuristic | 70.8% | 17 | 24 |

**States 56-76** (N=19)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 47.4% | 9 | 19 |
| Approximate advice | 73.7% | 14 | 19 |
| Approximate random check | 57.9% | 11 | 19 |
| Approximate counting heuristic | 78.9% | 15 | 19 |

## elimination

Source: `elimination_merged.csv` — N = 40

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 2.5% | 1 | 40 |
| Approximate advice | 92.5% | 37 | 40 |
| Approximate random check | 22.5% | 9 | 40 |
| Approximate counting heuristic | 92.5% | 37 | 40 |

### By state bins

**States 30-54** (N=17)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 5.9% | 1 | 17 |
| Approximate advice | 94.1% | 16 | 17 |
| Approximate random check | 5.9% | 1 | 17 |
| Approximate counting heuristic | 94.1% | 16 | 17 |

**States 55-78** (N=23)

| Variant | Accuracy | Found | N |
|---------|----------|-------|---|
| Approximate | 0.0% | 0 | 23 |
| Approximate advice | 91.3% | 21 | 23 |
| Approximate random check | 34.8% | 8 | 23 |
| Approximate counting heuristic | 91.3% | 21 | 23 |

