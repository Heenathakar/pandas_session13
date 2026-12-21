4.
<p>Draw a `sns.jointplot` of weight against mpg with `kind='reg'`, showing the scatter, regression line and marginal histograms, saved as 'mpg_joint.png'. Print the files matching `Path('.').glob('mpg_*.png')`, which must be six. Run Restart & Run All and push to 's13_mpg_seaborn' in your GitHub repo 'ds_analysis_portfolio'.</p>




import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Load MPG dataset and remove missing values
df = sns.load_dataset('mpg')
df = df.dropna()

# 2. Create jointplot
g = sns.jointplot(
    data=df,
    x='weight',
    y='mpg',
    kind='reg'
)

# 3. Add title
g.figure.suptitle('Car Weight vs MPG', y=1.02)

# 4. Save chart
g.savefig('mpg_joint.png')
plt.show()

print("Jointplot saved successfully!")

# 5. Find all six PNG files
files = sorted(Path('.').glob('mpg_*.png'))

for file in files:
    print(file)

# 6. Check total files
print("\nTotal PNG files:", len(files))

assert len(files) == 6, "Expected exactly 6 PNG files!"

print("All six PNG files are present!")
