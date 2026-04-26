from datetime import datetime


books = {
    101: {"name": "Python Basics", "author": "Harry", "available": True},
    102: {"name": "Data Structures", "author": "Cormen", "available": True},
    103: {"name": "Machine Learning", "author": "Andrew Ng", "available": True},
    104: {"name": "Web Development", "author": "John", "available": True}
}

issued_books = {}


def show_books():
    print("BOOK LIST:")

    for book_id, data in books.items():
        status = "Available" if data["available"] else "Issued"

        print(f"""
Book ID   : {book_id}
Book Name : {data['name']}
Author    : {data['author']}
Status    : {status}
""")


def add_book():

    book_id = int(input("Enter New Book ID : "))
    name = input("Enter Book Name : ")
    author = input("Enter Author Name : ")

    books[book_id] = {
        "name": name,
        "author": author,
        "available": True
    }

    print("Book Added Successfully!")


def issue_book():

    book_id = int(input("Enter Book ID to Issue : "))

    if book_id in books:

        if books[book_id]["available"]:

            student = input("Enter Student Name : ")
            date = input("Enter Issue Date (dd-mm-yyyy) : ")
            days = int(input("Issued For How Many Days : "))

            books[book_id]["available"] = False

            issued_books[book_id] = {
                "student": student,
                "date": date,
                "days": days
            }

            print("\nBook Issued Successfully!")

            print("""
Late Fine Notice:
1st Week  = 10 Rs/day
2nd Week  = 20 Rs/day
3rd Week  = 60 Rs/day
And so on...
""")

        else:
            print("Book Already Issued!")

    else:
        print("Book ID Not Found!")


def calculate_fine(extra_days):

    fine = 0
    week = 1

    while extra_days > 0:

        days = min(7, extra_days)

        fine += days * (10 * week)

        extra_days -= days
        week += 1

    return fine


def return_book():

    book_id = int(input("Enter Book ID to Return : "))

    if book_id in issued_books:

        return_date = input("Enter Return Date (dd-mm-yyyy) : ")

        issue_date = datetime.strptime(
            issued_books[book_id]["date"], "%d-%m-%Y"
        )

        ret_date = datetime.strptime(
            return_date, "%d-%m-%Y"
        )

        total_days = (ret_date - issue_date).days

        allowed_days = issued_books[book_id]["days"]

        if total_days <= allowed_days:

            print("Book Returned On Time!")
            print("No Fine Applied.")

        else:

            extra_days = total_days - allowed_days

            fine = calculate_fine(extra_days)

            print("Late Return!")
            print("Extra Days :", extra_days)
            print("Fine Amount :", fine, "Rs")

        books[book_id]["available"] = True
        del issued_books[book_id]

        print("Book Returned Successfully!")

    else:
        print("This Book Was Not Issued!")

def issued_record():

    print("ISSUED BOOKS")

    if len(issued_books) == 0:
        print("No Books Issued Yet.")

    else:
        for book_id, data in issued_books.items():

            print(f"""
Book ID       : {book_id}
Book Name     : {books[book_id]['name']}
Student Name  : {data['student']}
Issue Date    : {data['date']}
Allowed Days  : {data['days']}
""")


def main():

    while True:

        print("""
LIBRARY MENU
1. Show All Books
2. Add New Book
3. Issue Book
4. Return Book
5. Issued Book Records
6. Exit
""")

        choice = input("Enter Your Choice : ")

        if choice == "1":
            show_books()

        elif choice == "2":
            add_book()

        elif choice == "3":
            issue_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            issued_record()

        elif choice == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

main()