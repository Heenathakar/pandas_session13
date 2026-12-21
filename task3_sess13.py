
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load MPG dataset and remove missing values
df = sns.load_dataset('mpg')
df = df.dropna()

# --------------------------------
# Chart 1: Relplot (Line Chart)
# --------------------------------

g1 = sns.relplot(
    data=df,
    x='model_year',
    y='mpg',
    hue='origin',
    kind='line'
)

g1.figure.suptitle('MPG by Model Year and Origin', y=1.03)

g1.savefig('mpg_relplot.png')
plt.show()


# --------------------------------
# Chart 2: Catplot (Bar Chart)
# --------------------------------

g2 = sns.catplot(
    data=df,
    x='cylinders',
    y='mpg',
    kind='bar',
    errorbar=('ci', 95)
)

g2.figure.suptitle('Mean MPG by Number of Cylinders', y=1.03)

g2.savefig('mpg_catplot.png')
plt.show()


# --------------------------------
# Chart 3: Displot (Distribution)
# --------------------------------

g3 = sns.displot(
    data=df,
    x='mpg',
    hue='origin',
    kde=True
)

g3.figure.suptitle('MPG Distribution by Origin', y=1.03)

g3.savefig('mpg_displot.png')
plt.show()


print("All three charts saved successfully!")
