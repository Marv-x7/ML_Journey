
class Library:
    def __init__(self,LibraryName):
        self.books_name =[]



    def add_book(self,title,author,year):
        self.title = title
        self.author = author
        self.year = year
        self.books_name.append({"title" : self.title ,  "author" : self.author , "year" : self.year})
        print(f"Book added: {title}")


    def save_books(self,filename):
        self.filename = filename
        with open(self.filename , "w") as f:
            for book in self.books_name:
                f.write(f"title = {book['title']} author = {book['author']} year = {book['year']}\n")
                print("Books loaded!")

    def show_books(self):
        # with open(self.filename ,  "r") as f:
        #     info =  f.read()
        #     for line in f:
        #         print(f" Books: ",line.strip())
        for book in self.books_name:
            print(f"{book['title']} by {book['author']} in {book['year']}")
    print("Books loaded!")


    def load_books(self, filename):
        try:
         with open(filename, "r") as f:
            for line in f:
                print("Book:", line.strip())
        except FileNotFoundError:
            print("File not found!")
class DigitalLibrary(Library):
    def download_book(self,title):
        print(f"Downloading books: {title}")

lib = DigitalLibrary("Veloz99's Library")
lib.add_book("Harry Potter", "J.K Rowling", 1997)
lib.add_book("Rich Dad Poor Dad", "Robert Kiyosaki", 1997)
lib.show_books()
lib.save_books("library.txt")
lib.load_books("library.txt")
lib.download_book("Harry Potter")


