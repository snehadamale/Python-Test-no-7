class Book:
    def __init__(self,bid,name,price,author):
        self.bid=bid
        self.name=name
        self.price=price
        self.author=author

books={}
def add_b():
    bid=int(input("Enter the id of book"))
    if bid in books:
        print("Book is already exist")
    else:
        name=input("Enter the name of book")
        price=int(input("Enter the price of book"))
        author=input("Enter the author of book")
        b=Book(bid,name,price,author)
        books[bid]=b
        print("Book added successfully")
def delete_b():
    bid=int(input("Enter book id to delet"))
    if bid in books:
        del books[bid]
        print("Book is deleted successfully")
    else:
        print("Book not found")

def display_b():
    if len(books)==0:
        print("Books are not available")
    else:
        for bid in books:
            b=books[bid]
            print("Book id=",b.bid)
            print("Book name=",b.name)
            print("Book price=",b.price)
            print("Author=",b.author)

def search_b():
    bid=int(input("Enter book id to search"))

    if bid in books:
        b=books[bid]
        print("Book is found")
        print("Book id=", b.bid)
        print("Book name=",b.name)
        print("Book price=",b.price)
        print("Author=",b.author)
    else:
        print("Book not found")