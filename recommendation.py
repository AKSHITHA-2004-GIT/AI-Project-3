# AI Recommendation System

# Movie database with categories
movies = {
    "Interstellar": ["sci-fi", "space", "adventure"],
    "Avengers": ["action", "superhero", "sci-fi"],
    "Inception": ["sci-fi", "thriller"],
    "Titanic": ["romance", "drama"],
    "The Notebook": ["romance", "drama"],
    "John Wick": ["action", "thriller"],
    "Frozen": ["animation", "family"],
    "Coco": ["animation", "music", "family"]
}

# Get user interests
user_input = input("Enter your interests separated by commas: ")

# Convert input into list
user_preferences = user_input.lower().split(",")

# Remove extra spaces
user_preferences = [item.strip() for item in user_preferences]

print("\nRecommended Movies:\n")

# Recommendation logic
found = False

for movie, genres in movies.items():
    for preference in user_preferences:
        if preference in genres:
            print(movie)
            found = True
            break

# If no match found
if not found:
    print("No recommendations found.")