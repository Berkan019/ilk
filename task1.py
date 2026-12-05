movies = []

movie1 = input("Enter your first favorite movie: ")
movie2 = input("Enter your second favorite movie: ")
movie3 = input("Enter your third favorite movie: ")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print("Your favorite movies:", movies)
print("First movie:", movies[0])
print("Last movie:", movies[-1])
print("Number of movies:", len(movies))
#