1.
<p>Load seaborn's `mpg` dataset in a notebook named 'mpg_seaborn.ipynb', drop rows with missing values and print the shape. Build `sns.pairplot` for mpg, horsepower, weight and acceleration with `hue='origin'` and `corner=True`, saved as 'mpg_pairplot.png'. Hint: `pairplot` returns a `PairGrid`, so save it with `g.savefig('mpg_pairplot.png')`.</p>

import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load MPG dataset
df = sns.load_dataset('mpg')

# 2. Remove missing values
df = df.dropna()

# 3. Print dataset shape
print("Dataset shape:", df.shape)

# 4. Create pairplot
g = sns.pairplot(
    data=df,
    vars=['mpg', 'horsepower', 'weight', 'acceleration'],
    hue='origin',
    corner=True
)

# 5. Add title
g.figure.suptitle('MPG Dataset Pairplot by Origin', y=1.02)

# 6. Save pairplot
g.savefig('mpg_pairplot.png')

plt.show()

print("Pairplot saved successfully!")
