import requests
import bs4




def write_file(content):
    try:
        with open(r"C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise7\output.txt", 'w', encoding="utf-8") as f:
            f.write(content)
            print("Content stored in output.txt")

    except Exception as e:
        print(f"An error occurred: {e}")




url = "https://www.bbc.com/"
res = requests.get(url)
full_url_list = []
article_content = ''

soup = bs4.BeautifulSoup(res.text, "lxml")

articles = soup.find_all(class_ = 'sc-225578b-0')

for article in articles:
    link_tag = article.find('a')
    if link_tag and "href" in link_tag.attrs:
        # print(link_tag["href"])
        full_url = requests.compat.urljoin(url, link_tag["href"])
        # print(full_url)
        full_url_list.append(full_url)

print(len(full_url_list))
# print(type(full_url_list[0]))
for each_url in full_url_list:
    #Fetching only those urls that are new articles
    if 'news/articles' in each_url:
        # print(each_url)
        article_tag = bs4.BeautifulSoup(requests.get(each_url).text, 'lxml').find('article').find_all('p')
        headline_tag = bs4.BeautifulSoup(requests.get(each_url).text, 'lxml').find('article').find('h1')
        if headline_tag:
            # print('headline found')
            print(headline_tag.text)
            article_content += headline_tag.text

        if article_tag:
            # print("article found in " + each_url)
            # print(article_tag)
            # print(type(article_tag))
            for each_para in article_tag:
                article_content += each_para.text

        article_content += '\n\n'

write_file(article_content)




