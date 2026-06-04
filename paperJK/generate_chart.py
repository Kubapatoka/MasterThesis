import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

# Read data
conn_df = pd.read_csv('../OfficialResults/connectivity_merged_results.csv')
dist_df = pd.read_csv('../OfficialResults/distributivity_merged_results.csv')

# Filter: remove trivial cases
MIN_EQ = 3
conn_valid = conn_df[conn_df['Standard equivalence queries'] >= MIN_EQ].copy()
dist_valid = dist_df[dist_df['Standard equivalence queries'] >= MIN_EQ].copy()

# Remove outliers (IQR)
for df in [conn_valid, dist_valid]:
    Q1 = df['Standard equivalence queries'].quantile(0.25)
    Q3 = df['Standard equivalence queries'].quantile(0.75)
    IQR = Q3 - Q1
    mask = (df['Standard equivalence queries'] >= Q1 - 1.5*IQR) & (df['Standard equivalence queries'] <= Q3 + 1.5*IQR)
    df.drop(df[~mask].index, inplace=True)

# Create figure
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Associativity
ax = axes[0]
ax.boxplot([conn_valid['Standard equivalence queries'], conn_valid['Advice equivalence queries']],
           labels=['Standard L*', 'L* z porada'], widths=0.5)
ax.set_ylabel('Liczba zapytan o rownowaznosc')
ax.set_title('Lacznosc (Associativity)\nRedukcja: 78.5%')
ax.grid(True, alpha=0.3)

# Distributivity
ax = axes[1]
ax.boxplot([dist_valid['Standard equivalence queries'], dist_valid['Advice equivalence queries']],
           labels=['Standard L*', 'L* z porada'], widths=0.5)
ax.set_ylabel('Liczba zapytan o rownowaznosc')
ax.set_title('Rozdzielnosc (Distributivity)\nRedukcja: 64.0%')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('eq_queries_comparison.png', dpi=150, bbox_inches='tight')
print("Chart saved: eq_queries_comparison.png")
