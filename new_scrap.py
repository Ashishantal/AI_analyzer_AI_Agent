import requests
from bs4 import BeautifulSoup



def scrape_website(sector="technology"):
  url = f"https://news.google.com/rss/search?q={sector}+India"
 

  response = requests.get(url)
  soup = BeautifulSoup(response.content, "xml")

  news_list = []

  for item in soup.find_all("item")[:10]:  # top 10 news only
        title = item.title.text
        link = item.link.text

        news_list.append({
            "title": title,
            "link": link
        })

  return news_list

  
if __name__ == "__main__":
  data = scrape_website("pharmaceuticals")
  for item in data:
        print(item["title"])
        print(item["link"])
        print("-" * 40)