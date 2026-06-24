movies = {
    "Titanic": ["Avatar", "The Notebook", "A Walk to Remember"],
    "Avatar": ["Titanic", "Interstellar", "Guardians of the Galaxy"],
    "Inception": ["Interstellar", "The Matrix", "Shutter Island"],
    "Interstellar": ["Inception", "Gravity", "The Martian"]
}

movie = input("Enter a movie name: ")

if movie in movies:
    print("\nRecommended Movies:")
    for m in movies[movie]:
        print("-", m)
else:
    print("Movie not found in database.")