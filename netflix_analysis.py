import pandas as pd
import pandas as pd  # type: ignore[reportMissingModuleSource]
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('netflix_titles.csv')

print(df.head())
print("dataset shape:", df.shape)

print("\ndataset Information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

#data cleaning
df["director"] = df["director"].fillna("not available")
df["cast"] = df["cast"].fillna("not available") 
df["country"] = df["country"].fillna("not available")
df["rating"] = df["rating"].fillna("not Rated")

#check missing value again
print("\nMissing values after cleaning:")
print(df.isnull().sum())

#check dataset shape
print("\nDataset shape:")
print(df.shape)

#exploratory Data Analysis (EDA)
#1. count Movies and TV Shows
print("\nContent Type Distribution:")
print(df['type'].value_counts())

#2. Top 10 countries
print("\nTop 10 Countries:")
print(df['country'].value_counts().head(10))

#3. Content added per year
print("\nContent Added Per Year:")
print(df['release_year'].value_counts().sort_index().tail(10))

#4. top 10 genres
print("\nTop 10 Genres:")
print(df['listed_in'].value_counts().head(10))

#data visualization
import matplotlib.pyplot as plt
import seaborn as sns

#movie vs tv show 
plt.figure(figsize=(8,5))

sns.set_style('whitegrid')

ax = sns.countplot( #countplot() is main movie or tv shows ki total counting karta hai 
    data=df,
    x='type',
    hue='type',
    palette=["#E5094F", "#2D14EBFF"],
    legend=False
    )

plt.title('Netflix Content Distribution', fontsize=16 , fontweight='bold')
plt.xlabel('Content Type')
plt.ylabel('Number of Titles')

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.tight_layout()
plt.savefig('charts/content_type.png') 
#savefig() function charts ko image file me save karta hai , 
# 'charts/content_type.png' is the path where the chart will be saved
plt.show()  #show() function charts ko screen per show karta hai 

#Top 10 countries 
country_data = df['country'].dropna().str.split(', ').explode() 
#dropna() to remove NaN values, str.split(', ') to split multiple countries, and
#  explode() to create a new row for each country

top_countries = country_data.value_counts().head(10)
#value_counts() countries ki counting hai , head(10) top 10 countries ko select karne ke liye
plt.figure(figsize=(10,6))

sns.barplot(       #barplot() function is used create a horizontal bar charts  
    x=top_countries.values,
    y=top_countries.index,
    hue=top_countries.index,
    palette='Reds_r',
    legend=False
)

plt.title('Top 10 Countries by Netflix Content', fontsize=16 , fontweight='bold')
plt.xlabel('Number of Titles')
plt.ylabel('Country')

plt.tight_layout()
plt.savefig('charts/top_10_countries.png', dpi=300)
plt.show()

