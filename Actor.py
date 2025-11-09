
class Actor:
    def __init__(self, name="", surname="", birth_year=0, films=""):
        self.name = name
        self.surname = surname
        self.birth_year = birth_year
        self.films = films if films is not None else []

    def __str__(self):
        info = f"{self.name} {self.surname}, gimimo metai: {self.birth_year}"
        if self.films:
            info += f"\nFilmai: {', '.join(self.films)}"
        return info