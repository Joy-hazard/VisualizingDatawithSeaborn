# Import necessary libraries



import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

# Set the style
sns.set_theme(style="whitegrid")

# Load example dataset (you can replace this with your own data)
# Here I'm using one of Seaborn's built-in datasets for demonstration
tips = sns.load_dataset("tips")

# View the first few rows of data
print(tips.head())

# Sample monthly website traffic
data = {
    'month': ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
    'visits': [1200, 1350, 1600, 1800, 2000]
}

df = pd.DataFrame(data)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))
sns.lineplot(x='month', y='visits', data=df, marker='o')
plt.title("Monthly Website Visits")
plt.xlabel("Month")
plt.ylabel("Visits")
plt.show()


# Create a bar plot
plt.figure(figsize=(10, 6))
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Average Bill by Day")
plt.xlabel("Day")
plt.ylabel("Average Bill ($)")
plt.show()


# Create a box plot
plt.figure(figsize=(10, 6))
sns.boxplot(x="day", y="total_bill", data=tips)
plt.title("Bill Distribution by Day")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()


# Create a scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(x="total_bill", y="tip", hue="time", data=tips)
plt.title("Tips vs. Total Bill by Time of Day")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip Amount ($)")
plt.show()

# Lodad the mpg dataset
mpg = sns.load_dataset("mpg")

# Create a correlation matrix
corr = mpg.corr(numeric_only=True)



# Generate a heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Matrix of Vehicle MPG Dataset")
plt.show()

# Create a pairplot
sns.pairplot(tips, hue="time")
plt.suptitle("Relationships Between Variables", y=1.02)
plt.show()


# Create a catplot
sns.catplot(x="day", y="total_bill", hue="sex", kind="violin", data=tips)
plt.title("Bill Distribution by Day and Gender")
plt.show()

# Create a regression plot
plt.figure(figsize=(10, 6))
sns.regplot(x="total_bill", y="tip", data=tips)
plt.title("Tip vs. Total Bill with Regression Line")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip Amount ($)")
plt.show()


# Create a more complex regression plot
sns.lmplot(x="total_bill", y="tip", hue="smoker", col="time", data=tips, height=6)
plt.show()

# Available themes: darkgrid, whitegrid, dark, white, ticks
sns.set_theme(style="darkgrid")
plt.figure(figsize=(10, 6))
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Average Bill by Day (Dark Grid Theme)")
plt.show()


# Built-in palettes: deep, muted, pastel, bright, dark, colorblind
sns.set_palette("pastel")
plt.figure(figsize=(10, 6))
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Average Bill by Day (Pastel Palette)")
plt.show()

# Set a custom theme
sns.set_theme(style="white", palette="muted")
plt.figure(figsize=(12, 7))
ax = sns.barplot(x="day", y="total_bill", data=tips, color="#FF0000", edgecolor="black")

# Add bold white labels inside bars
for p in ax.patches:
    height = p.get_height()
    ax.annotate(f'{height:.2f}',
                (p.get_x() + p.get_width() / 2., height - 1),
                ha='center', va='top',
                color='white', fontsize=12, fontweight='bold')

# Customizing the title and labels
plt.title("Average Customer Bill by Day", fontsize=20, fontweight='bold', pad=25, color="#999999")
plt.xlabel("Day of Week", fontsize=14, labelpad=10, color="#444444")
plt.ylabel("Average Bill ($)", fontsize=14, labelpad=10, color="#444444")

# Customize background and grid
ax.set_facecolor("#f1f1f1")
plt.grid(axis='y', linestyle='-', alpha=0.6)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Improve tick labels
plt.xticks(fontsize=12, color="#999999")
plt.yticks(fontsize=12, color="#999999")

plt.tight_layout()
plt.show()

# Simulated funnel data
data = {
    "step": ["Landing Page", "Form Started", "Email Verified", "Account Created"],
    "users": [1000, 700, 500, 350]
}
df = pd.DataFrame(data)

# Plot
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))
ax = sns.barplot(x="step", y="users", data=df, palette="Blues_d")

# Add value labels
for bar in ax.patches:
    ax.annotate(f'{int(bar.get_height())}',
                (bar.get_x() + bar.get_width() / 2., bar.get_height()),
                ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.title("User Drop-Off Through Signup Funnel", fontsize=16, pad=20)
plt.xlabel("Signup Step", fontsize=12)
plt.ylabel("Number of Users", fontsize=12)
plt.tight_layout()
plt.show()

