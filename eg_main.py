from bs4 import BeautifulSoup
#import lxml

with open("website.html") as file:
    contents=file.read()

soup=BeautifulSoup(contents,"html.parser") # file and our parser to understand which type of content you are using
                # similarly if you are using the xml or lxml use accordingly
# print(soup.title)
# print(soup.title.name)
# print(soup.title.string)
# print(soup.p)
#
# all_components=soup.find_all(name="a")
# for tag in all_components:
    #print(tag.text)
    # print(tag.get("href"))

# h1_heading=soup.find(name="h1",id="name")
# print(h1_heading)
# print(h1_heading.text)
# h3_heading=soup.find(name="h3",class_="heading")
# print(h3_heading.name)
# print(h3_heading.get("class"))


# company_url=soup.select_one(selector="p a")
# print(company_url)
# print(company_url.get("href"))
# heading=soup.select_one(".heading")
# print(heading)
# name=soup.select("#name")
# print(name)
