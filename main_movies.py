import requests
from bs4 import BeautifulSoup


response=requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")

movies_list_web_page=response.text
soup=BeautifulSoup(movies_list_web_page,"html.parser")

movies_list=[]
all_movies=soup.find_all(name="h3",class_="title")
for movie in all_movies:
    movies_list.append(movie.text)  # movies_list=[movie.getText() for movie in all_movies]
movies_list=[movie for movie in movies_list[::-1]]# you can also use the reversed(movies_list)to get it


with open("movies.txt","w", encoding="utf-8") as file:
    for movie in movies_list:
        file.write(movie + "\n") #file.write(f"{movie}\n")