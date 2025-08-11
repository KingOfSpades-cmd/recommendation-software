import csv

movies = []

with open('movie_metadata_genres.csv', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        row['genres'] = row['genres'].split('|')
        movies.append(row)

#Test to see if the data is read correctly
# for movie in movies:
#     print(movie)

unique_genres = set()
for movie in movies:
    unique_genres.update(movie['genres'])

print("Unique genres:")
for genre in sorted(unique_genres):
    print(genre)