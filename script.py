# Movie Recommendation Script
# This is a simple movie recommendation program that lets you pick genres and get movie suggestions.
# Made by an amateur coder for learning purposes :)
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

# Collect unique genres from the dataset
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


# Let user try out the autocomplete feature (optional Can be removed)
user_input = input("Type the beginning of a genre: ")
suggestions = autocomplete_genre(user_input, unique_genres)
print("Suggestions:", suggestions)

# Let the user select genres for reccomendations
selected_genres = []

while True:
    user_input = input("\nType the beginning of a genre (or press 'Enter' to finish): ").strip()
    if not user_input:
        break
    suggestions = autocomplete_genre(user_input, unique_genres)
    if not suggestions:
        print("No genre found. Try again.")
        continue
    print("Suggestions:", suggestions)
    chosen = input("Type the full genre name from the suggestions: ").strip()
    if chosen in unique_genres and chosen not in selected_genres:
        selected_genres.append(chosen)
    else:
        print("Invalid choice or genre already selected.")
    
if not selected_genres:
    print("No genres selected.")
    exit()


# Reccomend movies that match any of the selected genres
reccomended = [
    movie for movie in movies if any(genre in movie['genres'] for genre in selected_genres)
]

print(f"\n Movies matching genres {selected_genres}:")
for movie in reccomended:
    print(f"- {movie['title']}")
if not reccomended:
    print("No movies found matching the selected genres.")

# End of the script!!
# Note: This script is a basic implementation and can be improved with better error handling, user interface, and data management.