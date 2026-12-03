import json

with open("info.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------
""" 
def filtering(x, y):
    count = 0
    for i in range(x, y):
        anime = anime_list[i]
        if anime["score"] > 9.0:
            print(anime["title"], anime["score"])
            count += 1
    print(f"There are {count} different animes!")
filtering(0, len(anime_list))
     """


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------
def accumulator(x, y):  
    average = 0
    score = 0
    z = 0
    for i in range(x, y):
        anime = anime_list[i]
        rating = anime["score"]
        
        average += rating
       
        score += 1
     
        average//score == z  

    print(f"Your average is {average/score:.2f}")
accumulator(0, len(anime_list))


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
def maximum(x, y):
    top = []
    for high in range(x, y):
        if anime_list[high]["episodes"] is not None:
            top.append(anime_list[high]["episodes"])
    for high in range(x, y):
        if max(top) == anime_list[high]["episodes"]:
            print(f"The anime with the most episodes is {anime_list[high]['title']} with {anime_list[high]['episodes']} episodes. ")
maximum(0, len(anime_list))
                
            





max(0,len(anime_list))
#4 SHOWS NO EPISODE


# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

def genrefinder(x, y):
    genrelist= []
    for item in anime_list:
        for i in item["genres"]:
            if "Comedy" in i['name']:
                genrelist.append(item["title"])
    print(f'These are the animes that have the comedy genre {genrelist}')
genrefinder(0,len(anime_list))