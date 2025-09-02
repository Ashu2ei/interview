class Book:
    def __init__(self, title, author):
        self.author = author
        self.title = title
    
    def get_book_info(self):
        return f"{self.title} by {self.author}"
    
    def save_book_to_file(self):
        with open(f"{self.title}.txt","w") as file:
            file.write(self.get_book_info())

# book_obj = Book("Godan","Munshi Premchand")
# print(book_obj.save_book_to_file())
############### Above is not a good desing as it is serving 2 puspose,generally it should handle only one case

# Correct Desing

class Book:
    def __init__(self, title, author):
        self.author = author
        self.title = title

    def get_book_detail(self):
        return f"{self.title} by {self.author}"

class BookRepository:
    def save_to_directory(self,book):
        with open(f"{book.title}.txt","w") as file:
            file.write(book.get_book_detail())

# book_obj = Book('Godan',"MunshiPremchand")
# book_repo = BookRepository()
# book_repo.save_to_directory(book_obj)

##########################################################







class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
    
    def get_book_detail(self):
        return f"Book name is {self.name} and the author is {self.author}"
    
class BookRepository(Book):

    def save_to_repo(self):
        with open("book.txt", "w") as file:
            file.write(f"{self.get_book_detail()}")
# repo_obj = BookRepository("Pus Ki rat", "Premchand")
# repo_obj.save_to_repo()

#############################################################

class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
    
    def get_book_detail(self):
        return f"Book name is {self.name} and the author is {self.author}"
    
class BookRepository:

    def save_to_repo(self, book):
        with open(f"{book.name}.txt", "w") as file:
            file.write(f"{book.get_book_detail()}")

book_obj = Book("Testing", "Writer")
repo_obj = BookRepository()
repo_obj.save_to_repo(book_obj)