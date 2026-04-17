"""
Program: Movie Information Storage Using Dictionary

"""


# DATA STORAGE


# Empty dictionary to store all movies
movies = {}


# INPUT SECTION


# Loop to get details of 3 movies
for i in range(3):
    print(f"\nEnter details for Movie {i+1}")

    # Taking movie details
    title = input("Title: ")
    director = input("Director: ")
    year = input("Release Year: ")
    rating = input("Rating: ")

    # Storing in nested dictionary
    movies[title] = {
        "Director": director,
        "Year": year,
        "Rating": rating
    }


# OUTPUT SECTION


print("\n===== MOVIE DETAILS =====")

# Display movie information in formatted way
for title, info in movies.items():
    print(f"\nTitle: {title}")
    print(f"Director: {info['Director']}")
    print(f"Release Year: {info['Year']}")
    print(f"Rating: {info['Rating']}")
