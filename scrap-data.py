from bs4 import BeautifulSoup
import requests
import pandas as pd

url = 'https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue'

# Add headers with a User-Agent so Wikipedia doesn't block you
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/116.0 Safari/537.36"
}

page = requests.get(url,headers=headers)
soup = BeautifulSoup(page.text, 'html.parser')

table = soup.find_all('table')[0]
world_titles = table.find_all('th')

world_table_titles = [title.text.strip() for title in world_titles]

table_rows = table.find_all('tr')
data = []

for row in table_rows[1:]:  # skip header row
    cols = row.find_all(['td'])
    cols = [col.text.strip() for col in cols]
    data.append(cols)
df = pd.DataFrame(data, columns=world_table_titles)
df.to_excel('us_companies.xlsx', index=False)
df.to_csv("us_companies.csv", index=False)