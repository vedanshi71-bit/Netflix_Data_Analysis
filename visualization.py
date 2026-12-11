import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('netflix_titles.csv')

plt.figure(figsize=(12,6))

sns.countplot( 
 #sns.countplot() main har category ki frequency count karta hai.  
    data=df,  #hamara Netflix dataset hai.
    x='release_year',
    color='red',
)

plt.title('Content Added Per Year', fontsize=16)
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=90)
#Years ko 90 degrees rotate karta hai, jisse labels overlap nahi hote
plt.tight_layout()
#Graph ke elements ko properly adjust karta hai taaki labels cut na hon
plt.savefig("charts/release_year.png")
#Graph ko charts folder mein PNG image ke form mein save karta hai


#movie vs TV Show 
plt.figure(figsize=(8,5))

sns.countplot( data=df, x='type', 
    hue='type',
    palette=["#E5094F", "#2D14EBFF"], 
    legend=False
)
plt.title('Movies vs TV Shows on Netflix', fontsize=16)
plt.xlabel('Content Type')
plt.ylabel('Number of Titles')

plt.tight_layout()
plt.savefig('charts/content_type.png')
plt.show()

#content rating distribution
plt.figure(figsize=(10,5))
rating_count = df['rating'].value_counts().head(10)
sns.barplot( #barplot() function bar chart banata hai, jisme x-axis aur y-axis ke values ko plot karta hai
    x=rating_count.index, 
    y=rating_count.values,
    hue=rating_count.index,
    palette='viridis', #viridis color palette ka use karta hai
    legend=False,
)

plt.title('Top 10 Content Ratings on Netflix', fontsize=16)
plt.xlabel('Content Rating')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig('charts/content_rating.png', dpi=300)
plt.show()

#content release trend 
plt.figure(figsize=(10,5)) 

year_count = df['release_year'].value_counts().sort_index()

sns.lineplot( # lineplot() function line chart banata hai, jisme x-axis aur y-axis ke values ko plot karta hai
    x=year_count.index, 
    y=year_count.values,
    marker='o', #marker='o' line ke points ko circle se mark karta hai
    color='blue',
)

plt.title('Content Release Trend on Netflix', fontsize=16)
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('charts/content_release_trend.png', dpi=300) #savefig() function chart ko image file me save karta hai , 'charts/content_release_trend.png' is the path where the chart will be saved
plt.show()

#top 10 counteries on netflix 
plt.figure(figsize=(10,5))
country_count = (
    df['country']
    .dropna() #does not include NaN values in the count ,, dropna missing country value remove karta hai
    .str.split(', ') #str.split(', ') multiple countries ko split(separate) karta hai
    .explode() #explode() function multiple countries ko separate rows me convert karta hai
    .value_counts() #value_counts() function each country ki frequency count karta hai
    .head(10) #head(10) function top 10 countries ko select karta hai
)

sns.barplot( #barplot() function bar chart banata hai, jisme x-axis aur y-axis ke values ko plot karta hai
    x=country_count.values, 
    y=country_count.index,
    color='green',
)

plt.title('Top 10 Countries Producing Netflix Content', fontsize=16)
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.tight_layout()

plt.savefig('charts/top_10_countries.png', dpi=300)
 #savefig() function chart ko image file me save karta hai , 
 # 'charts/top_10_countries.png' is the path where the chart will be saved
plt.show() 

#top 10 genres on netflix
plt.figure(figsize=(10,5))  

genre_count = (
    df['listed_in']
    .dropna() #does not include NaN values in the count ,, dropna missing genre value remove karta hai
    .str.split(', ') #str.split(', ') multiple genres ko split(separate) karta hai
    .explode() #explode() function multiple genres ko separate rows me convert karta hai
    .value_counts() #value_counts() function each genre ki frequency count karta hai
    .head(10) #head(10) function top 10 genres ko select karta hai
)

sns.barplot( #barplot() function bar chart banata hai, jisme x-axis aur y-axis ke values ko plot karta hai
    x=genre_count.values,
    y=genre_count.index,
    color='purple',
)
plt.title('Top 10 Genres on Netflix', fontsize=16)
plt.xlabel('Number of Titles')
plt.ylabel('Genre')

plt.tight_layout()
plt.savefig('charts/top_10_genres.png', dpi=300)
plt.show()

#movie vs TV show by country 
plt.figure(figsize=(7,5))

type_country_count = df['type'].value_counts()

plt.pie( #pie() function pie chart banata hai, 
    type_country_count.values, 
    labels=type_country_count.index, #labels categories ka name show karta hai 
    autopct='%1.1f%%', #autopct='%1.1f%%' pie chart ke slices ke (percentage ko show karta hai)
    colors=['skyblue','orange'],# pie chart ke slices ke colors ko set karta hai
    startangle=90, #startangle=90 pie chart ko 90 degree se rotate karta hai
)

plt.title('Movies vs TV Shows Distribution')
plt.tight_layout()
plt.savefig('charts/movies_vs_tv_shows.png', dpi=300)
plt.show()

#monthly content addition trend
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
 #pd.to_datetime() function date_added column ko datetime format me convert karta hai,
 #errors='coerce' invalid date values ko NaT me convert karta hai
df['month_added'] = df['date_added'].dt.to_period('M')
 #dt.to_period('M') function date_added column ke month ko extract karta hai

monthly_count = df['month_added'].value_counts().sort_index()
plt.figure(figsize=(10,5))

sns.barplot(
    x=monthly_count.index,
    y=monthly_count.values,
    color='purple',
)

plt.title('Monthly Content Addition Trend')
plt.xlabel('Month')
plt.ylabel('Number of Titles')

plt.xticks(range(12),[
    'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
])

plt.tight_layout()
plt.savefig('charts/monthly_content_addition.png', dpi=300)
plt.show()

# Content Rating Distribution

plt.figure(figsize=(10,5))

rating_counts = df['rating'].value_counts().head(10)

sns.barplot( #barplot rating ka comparison karta hai 
    x=rating_counts.index,
    y=rating_counts.values,
    color='orange'
)

plt.title('Top 10 Content Ratings on Netflix')
plt.xlabel('Content Rating')
plt.ylabel('Number of Titles')

plt.xticks(rotation=45) # rotation 45 lables ko readable banata hai
plt.tight_layout()

plt.savefig('charts/content_rating.png', dpi=300)
plt.show() 

# Top 10 Directors on Netflix

plt.figure(figsize=(10,5))

director_counts = (
    df['director']
    .dropna()
    .str.split(',') #muliple directors ko separarte karta hai 
    .explode() #directors ko individual rows main convert karta hai 
    .str.strip()
    .value_counts() #title ko count karta hai
    .head(10) #top 10 only 
)

sns.barplot(
    x=director_counts.values,
    y=director_counts.index,
    color='teal'
)

plt.title('Top 10 Directors on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Director')

plt.tight_layout()
plt.savefig('charts/top_directors.png', dpi=300)
plt.show()

# Year-wise Movies vs TV Shows Analysis

plt.figure(figsize=(12,6))

year_type = df.groupby( 
    #groupby() year aur content type ke according data group karta hai
    ['release_year', 'type']
).size().reset_index(name='count')
#size() function group ke size ko count karta hai, 
# reset_index(name='count') function index ko reset karta hai aur count column ka naam 'count' set karta hai

year_type = year_type[year_type['release_year'] >= 2000]

sns.lineplot(
    data=year_type,
    x='release_year',
    y='count',
    hue='type', #hue='type' line chart me movies aur tv shows ko alag color me show karta hai
    marker='o' #data point show karta hai, jisse line chart me points visible hote hain
)

plt.title('Movies vs TV Shows Over the Years')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')

plt.tight_layout()
plt.savefig('charts/year_wise_content.png', dpi=300)
plt.show()

# Top 10 Actors on Netflix

plt.figure(figsize=(10,5))

actor_counts = (
    df['cast'] #actors ka data select karta hai
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts() #har actors ke apperanace count karta hai
    .head(10)
)

sns.barplot(
    x=actor_counts.values,
    y=actor_counts.index,
    color='purple'
)

plt.title('Top 10 Actors on Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Actors')

plt.tight_layout()
plt.savefig('charts/top_actors.png', dpi=300)
plt.show() 

# Final Data Insights

total_titles = len(df) #len(df) function total number of titles ko count karta hai

movie_count = (df['type'] == 'Movie').sum() 
#sum() function total number of movies ko count karta hai
tv_count = (df['type'] == 'TV Show').sum()

top_genre = (
    df['listed_in']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .idxmax() #idxmax() function sabse zyada frequent genre ko return karta hai
)

top_country = (
    df['country']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
    .value_counts()
    .idxmax()
)

print("\n===== NETFLIX DATA ANALYSIS INSIGHTS =====")

print("Total Titles:", total_titles)
print("Total Movies:", movie_count)
print("Total TV Shows:", tv_count)
print("Most Common Genre:", top_genre)
print("Top Content Producing Country:", top_country)