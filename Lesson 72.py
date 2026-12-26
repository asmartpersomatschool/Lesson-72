#You are a part of a survey team trying to analyze the life expectancy of different categories. A dataset of Life Expectancy for different countries for the year 2007 is provided to you. Various features may be a responsible factor for different life expectancies.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('gapminder(2007).csv')

category_counts = df.groupby('continent').size()

plt.figure(figsize=(7, 7))
plt.pie(
    category_counts,
    labels=category_counts.index,
    autopct='%.2f%%',
    labeldistance=1.15,
    wedgeprops={'linewidth': 2, 'edgecolor': 'white'}
)
plt.title('Proportion of Countries by Category (2007)')
plt.show()

df['Life_Exp_Category'] = pd.cut(
    df['life_exp'],
    bins=[0, 60, 75, 100],
    labels=['Low (<60)', 'Medium (60-75)', 'High (>75)']
)

composition_table = pd.crosstab(df['continent'], df['Life_Exp_Category'])

composition_table.plot.bar(stacked=True, figsize=(8, 5))
plt.title('Life Expectancy Composition by Continent (2007)')
plt.xlabel('Continent')
plt.ylabel('Number of Countries')
plt.xticks(rotation=45)
plt.legend(title='Life Expectancy Tier')
plt.tight_layout()
plt.show()
#You have been given a dataset that consists of details of the weather of London city for the year 2006. You have to perform certain tasks related to visualizations on the given dataset.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Weather Dataset.csv')

df['Formatted Date'] = pd.to_datetime(df['Formatted Date'], utc=True)
df = df.sort_values('Formatted Date')

df.plot(x='Formatted Date', y='Temperature (C)', figsize=(10, 5))
plt.title('London Temperature Throughout 2006')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

df.plot.area(x='Formatted Date', y='Humidity', alpha=0.6, figsize=(10, 5))
plt.title('London Humidity Trend Throughout 2006')
plt.xlabel('Date')
plt.ylabel('Humidity')
plt.tight_layout()
plt.show()