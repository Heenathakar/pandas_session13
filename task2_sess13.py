2.
<p>Compute the correlation matrix of the numeric columns with `corr(numeric_only=True)` and draw `sns.heatmap` with `annot=True`, `fmt='.2f'`, `cmap='coolwarm'`, `vmin=-1` and `vmax=1`, hiding the upper triangle with an `np.triu` mask. Save it as 'mpg_corr.png' and print the column most negatively correlated with mpg.</p>



import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Calculate correlation matrix
corr_matrix = df.corr(numeric_only=True)

print("Correlation Matrix:")
print(corr_matrix)

# 2. Create upper triangle mask
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))

# 3. Draw heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    corr_matrix,
    annot=True,
    fmt='.2f',
    cmap='coolwarm',
    vmin=-1,
    vmax=1,
    mask=mask
)

# 4. Add title
plt.title('MPG Dataset Correlation Heatmap')

# 5. Save and display
plt.tight_layout()
plt.savefig('mpg_corr.png')
plt.show()

# 6. Find most negatively correlated column with mpg
mpg_corr = corr_matrix['mpg'].drop('mpg')

most_negative = mpg_corr.idxmin()
negative_value = mpg_corr.min()

print("Most negatively correlated column with mpg:", most_negative)
print("Correlation value:", round(negative_value, 2))

