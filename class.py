class movie:
    def __init__(self, moviename, year, genre):
        self.moviename = moviename
        self.year = year
        self.genre = genre
    
    def genre(self):
        print(f"This {self.moviename} is a {self.genre} movie")

class horror(movie):
    def horrormovie(self):
        print(f"{self.moviename} was  released in the year {self.year}")

