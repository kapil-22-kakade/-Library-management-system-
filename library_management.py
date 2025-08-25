import mysql.connector as a

# Establish connection to the MySQL database
con = a.connect(host="localhost", user="root", passwd="9699", database="library")

# Function to add a new book to the library
def add_book():
    bn = input("Enter BOOK Name: ")
    c = input("Enter BOOK Code: ")
    t = input("Total Books: ")
    s = input("Enter Subject: ")
    data = (bn, c, t, s)
    sql = 'insert into books values(%s, %s, %s,%s)'
    cursor = con.cursor()
    cursor.execute(sql, data)
    con.commit()
    print(">---------------------------------------------")
    print("Data Entered Successfully")
    main()

# Function to issue a book to a user
def issue_book():
    n = input("Enter Name: ")
    r = input("Enter PRN No : ")
    co = input("Enter Book Code: ")
    d = input("Enter Date : ")
    a = "insert into issue values(%s, %s, %s,%s)"
    data = (n, r, co, d)
    cursor = con.cursor()
    cursor.execute(a, data)
    con.commit()
    print(">---------------------------------")
    print("Book issued to : ", n)
    update_book_quantity(co, -1)

# Function to submit a book back to the library
def submit_book():
    n = input("Enter Name: ")
    r = input("Enter PRN No: ")
    co = input("Enter Book Code: ")
    d = input("Enter Date : ")
    a = "insert into submit values(%s, %s, %s, %s)"
    data = (n, r, co, d)
    cursor = con.cursor()
    cursor.execute(a, data)
    con.commit()
    print(">--------------------------")
    print("Book Submitted from: ", n)
    update_book_quantity(co, 1)

# Function to update the total quantity of a book
def update_book_quantity(co, u):
    a = "select TOTAL from books where BCODE = %s"
    data = (co,)
    cursor = con.cursor()
    cursor.execute(a, data)
    myresult = cursor.fetchone()
    t = myresult[0] + u
    sql = "update books set TOTAL = %s where BCODE = %s"
    d = (t, co)
    cursor.execute(sql, d)
    con.commit()
    main()

# Function to delete a book from the library
def delete_book():
    ac = input("Enter Book Code: ")
    a = "delete from books where BCODE = %s"
    data = (ac,)
    cursor = con.cursor()
    cursor.execute(a, data)
    con.commit()
    main()

# Function to display all books in the library
def display_books():
    a = "select * from books"
    cursor = con.cursor()
    cursor.execute(a)
    myresult = cursor.fetchall()
    for i in myresult:
        print("Book Name : ", i[0])
        print("Book Code : ", i[1])
        print("Total: ", i[2])
        print(">-----------------------------")
    main()

# Main function to present options to the user
def main():
    print("<<<<<<<<<<<<<<<<<<<LAIBRARY_MANAGER-TEAM_SIGMA.>>>>>>>>>>>>>>>>>>>>>>>>>\n1. ADD BOOK\n2. ISSUE BOOK\n3. SUBMIT BOOK\n4. DELETE BOOK\n5. DISPLAY BOOKS")
    choice = input("Enter Task No: ")
    print(">------------------------")
    if choice == '1':
        add_book()
    elif choice == '2':
        issue_book()
    elif choice == '3':
        submit_book()
    elif choice == '4':
        delete_book()
    elif choice == '5':
        display_books()
    else:
        print("Wrong choice..........")
        main()

# Function to validate password before accessing the main menu
def password_verification():
    ps = input("Enter Password: ")
    if ps == "sigma9699":
        main()
    else:
        print("Wrong Password")
        password_verification()

# Initial function call to start the program
password_verification()
