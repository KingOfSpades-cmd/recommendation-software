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

def autocomplete_genre(partial, genres):
    """Return a list of genres that start with the given partial input (case-insensitive)."""
    partial = partial.lower()
    return [genre for genre in genres if genre.lower().startswith(partial)]

user_input = input("Type the beginning of a genre: ")
suggestions = autocomplete_genre(user_input, unique_genres)
print("Suggestions:", suggestions)