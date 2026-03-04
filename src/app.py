# These are the two most important modules that we are importing for this web-scraping project
# requests - which lets us do an HTTP GET request - basically allowing us to pull in information in the form of HTML text into our Python Script
# Beautiful Soup basically lets us manipulate that HTML text easily using the built-in methods there. Using Beautiful Soup, we can turn that HTML into a list of dicts that then we pass off to pandas
from bs4 import BeautifulSoup
import requests

# other modules that do other stuff
import time
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
import io 
import os

# Select the resource to download
# Here, we assign a string value called resource_url, which contains a string of the url of the website we will be scraping
resource_url = "https://www.scrapethissite.com/pages/simple/"

# Request to download the file from the Internet
# Not totally sure what the time.sleep(10) thing really does here, but it adds 10 seconds to the program's runtime
# time.sleep(10)

# This line sends an HTTP GET request, which is one of the most fundamental processes in the internet. It establishes a relationship between the client (me) and the server (scrapethissite.com) for info
response = requests.get(resource_url)

# If the request has been executed correctly (code 200), then the HTML content of the page has been downloaded
if response:
    # We transform the flat HTML into real HTML (structured and nested, tree-like)
    soup = BeautifulSoup(response.text, 'html.parser')

# This should only execute if there was an error. This line should also give us info on what kind of error we get. 
else: 
    raise Exception(f"Error accessing the page: {response.status_code}")



# Grab every country div on the page
countries = soup.find_all('div', class_='country')

# Loop through each one and extract the data, we want to add that data to a list of dictionaries - which can then easily be converted to a Dataframe. 
data = []

for country in countries:
    name = country.find('h3', class_='country-name').text.strip()
    capital = country.find('span', class_='country-capital').text.strip()
    population = country.find('span', class_='country-population').text.strip()
    area = country.find('span', class_='country-area').text.strip()
    
    data.append({
        'Country': name,
        'Capital': capital,
        'Population': population,
        'Area': area
    })

df = pd.DataFrame(data)

# Convert Population and Area to numeric values
df['Population'] = pd.to_numeric(df['Population'], errors='coerce')
df['Area'] = pd.to_numeric(df['Area'], errors='coerce')

# Replace the string 'None' with actual NaN (missing value marker)
df['Capital'] = df['Capital'].replace('None', pd.NA)

# Drop any rows where critical information is missing
df.dropna(inplace=True)

# Reset the index so row numbers are clean after dropping rows
df.reset_index(drop=True, inplace=True)




# Step 1: Create a connection to a database
# If the file doesn't exist yet, sqlite3 automatically creates it
conn = sqlite3.connect('countries2.db')
cursor = conn.cursor()

# Step 2: Create the table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS countries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        country TEXT,
        capital TEXT,
        population REAL,
        area REAL
    )
''')

# Step 3: Insert the values from your DataFrame
for _, row in df.iterrows():
    cursor.execute('''
        INSERT INTO countries (country, capital, population, area)
        VALUES (?, ?, ?, ?)
    ''', (row['Country'], row['Capital'], row['Population'], row['Area']))

# Step 4: Commit the changes and close the connection
conn.commit()
conn.close()


# Sort and grab the top 10 most populous countries
top_population = df.nlargest(10, 'Population')

plt.figure(figsize=(12, 6))
sns.barplot(data=top_population, x='Country', y='Population', palette='Blues_d')
plt.title('Top 10 Most Populous Countries')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# Sort and grab the top 10 largest countries by area
top_area = df.nlargest(10, 'Area')

plt.figure(figsize=(12, 6))
sns.barplot(data=top_area, x='Country', y='Area', palette='Greens_d')
plt.title('Top 10 Largest Countries by Area (km²)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()


# Scatterplot of Population vs Area
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Area', y='Population')
plt.title('Population vs Area')
plt.xlabel('Area (km²)')
plt.ylabel('Population')
plt.tight_layout()
plt.show()



