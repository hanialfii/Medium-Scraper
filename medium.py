from bs4 import BeautifulSoup
import pandas as pd

datas = []
with open("medium.html", "r", encoding="utf-8") as file:
    content = file.read()


soup = BeautifulSoup(content, "html.parser")
all_content = soup.find("div", attrs={"class": "y bf"})
article = all_content.find_all("article")
for articles in article:
    title = articles.find("h2")
    author =articles.find("p", attrs={"class": "as b ar an bw hf hg hh hi hj hk hl cn"})
    link = articles.find("a", href=True)
    publish_date = articles.find("span", attrs={"class": "as b ar an ap"})
    for publish in publish_date:
        date = publish.find("div", attrs={"class": "o p hq"})
        
        dict_data = {
            "Title": title.get_text() if title else None,
            "Author": author.get_text() if author else None,
            "Link": link['href'] if link else None,
            "Publish Date": date.text.replace(" icon", "")if date else None
        }
        datas.append(dict_data)
        df = pd.DataFrame(datas)
        df.to_csv("medium.csv", index=False)


