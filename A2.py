class Library:
    def __init__(self, list, name):
        self.booklist = list
        self.name = name
    def displayBooks(self):
        print(f"We have following books in our library: {self.name}")
        for book in self.booklist:
            print(book)
    def addbook(self, book):
        self.booklist.append(book)
        print("Book has been added to the book list")
    def returnBook(self, book):
        self.lendDict.pop(book)

if __name__ == '__main__':
    books = Library(['Python','Rich dad Poor dad','Harry potter','C++ Basics'],"Let's upskill library" )      
    while(True):
        print(f"Welcome to the {books.name}.Enter your choice to continue")
        print("1. Display Books")
        print("2. Add a Book")
        print("3. Return a Book")
        user_choice = input()
        if user_choice not in ['1','2','3']:
            print("Please enter a valid option")
            continue
        else:
            user_choice = int(user_choice)

        if user_choice == 1:
            books.displayBooks()
        elif user_choice == 2:
            book = input("Enter the name of the book you want to add:")
            book.addBook(book)
        elif user_choice == 3:
            book = input("Enter the name of the book you want to return:")
            book.returnBook(book)
        else:
            print("Not a valid option")

        print("Press q to quit and c to continue")
        user_choice2 = ""
        while(user_choice2!="c" and user_choice2!="q"):
            uset_choice2 = input()
            if user_choice2 == "q":
                exit()
            elif user_choice2 == "c":
                continue
