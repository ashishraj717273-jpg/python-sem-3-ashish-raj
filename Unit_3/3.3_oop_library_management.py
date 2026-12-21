# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 3
# Question    : 3.3

class LibraryError(Exception):
    pass

class InvalidISBNError(LibraryError):
    pass

class DuplicateRecordError(LibraryError):
    pass

class RecordNotFoundError(LibraryError):
    pass

class BookUnavailableError(LibraryError):
    pass

class BorrowLimitExceededError(LibraryError):
    pass

class LoanNotFoundError(LibraryError):
    pass

class Book:
    def __init__(self, isbn, title, author, copies=1):
        isbn = str(isbn).strip().upper()
        title = title.strip()
        author = author.strip()
        if not self.is_valid_isbn(isbn):
            raise InvalidISBNError(f"'{isbn}' is not a valid ISBN-10 or ISBN-13.")
        if not title:
            raise ValueError("Book title cannot be empty.")
        if not author:
            raise ValueError("Author name cannot be empty.")
        if not isinstance(copies, int) or copies < 1:
            raise ValueError("Copies must be a positive whole number.")

        self.isbn = isbn
        self.title = title
        self.author = author
        self._total_copies = copies
        self._available_copies = copies

    @staticmethod
    def is_valid_isbn(isbn):
        cleaned = str(isbn).replace("-", "").replace(" ", "").upper()
        if len(cleaned) == 10:
            if not cleaned[:9].isdigit():
                return False
            if not (cleaned[9].isdigit() or cleaned[9] == "X"):
                return False
            total = 0
            for index, char in enumerate(cleaned):
                value = 10 if char == "X" else int(char)
                total += (10 - index) * value
            return total % 11 == 0
        if len(cleaned) == 13:
            if not cleaned.isdigit():
                return False
            total = 0
            for index, char in enumerate(cleaned):
                total += (1 if index % 2 == 0 else 3) * int(char)
            return total % 10 == 0
        return False

    @property
    def total_copies(self):
        return self._total_copies

    @property
    def available_copies(self):
        return self._available_copies

    @property
    def is_available(self):
        return self._available_copies > 0

    def checkout_copy(self):
        if not self.is_available:
            raise BookUnavailableError(f"'{self.title}' is currently unavailable.")
        self._available_copies -= 1

    def return_copy(self):
        if self._available_copies >= self._total_copies:
            raise LibraryError(f"All copies of '{self.title}' are already in the catalog.")
        self._available_copies += 1

    def __str__(self):
        status = f"{self._available_copies}/{self._total_copies} available"
        return f"{self.isbn} | {self.title:<28} | {self.author:<20} | {status}"

class Member:
    borrow_limit = 2

    def __init__(self, member_id, name):
        member_id = member_id.strip().upper()
        name = name.strip()
        if not member_id:
            raise ValueError("Member ID cannot be empty.")
        if not name:
            raise ValueError("Member name cannot be empty.")
        self.member_id = member_id
        self.name = name
        self._borrowed_isbns = []
        self._fine_balance = 0.0

    @property
    def borrowed_isbns(self):
        return list(self._borrowed_isbns)

    @property
    def borrowed_count(self):
        return len(self._borrowed_isbns)

    @property
    def fine_balance(self):
        return self._fine_balance

    def can_borrow(self):
        return self.borrowed_count < type(self).borrow_limit

    def add_borrowed(self, isbn):
        if isbn in self._borrowed_isbns:
            raise LibraryError("This member already has a copy of that book.")
        if not self.can_borrow():
            raise BorrowLimitExceededError(
                f"{self.name} has reached the borrowing limit of "
                f"{type(self).borrow_limit} book(s)."
            )
        self._borrowed_isbns.append(isbn)

    def remove_borrowed(self, isbn):
        if isbn not in self._borrowed_isbns:
            raise LibraryError("This member has not borrowed that book.")
        self._borrowed_isbns.remove(isbn)

    def add_fine(self, amount):
        if amount < 0:
            raise ValueError("Fine amount cannot be negative.")
        self._fine_balance = round(self._fine_balance + amount, 2)

    def pay_fine(self, amount):
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")
        if amount > self._fine_balance:
            raise ValueError(
                f"Payment exceeds outstanding fine of Rs. {self._fine_balance:.2f}."
            )
        self._fine_balance = round(self._fine_balance - amount, 2)
        return self._fine_balance

    def __str__(self):
        borrowed = ", ".join(self._borrowed_isbns) or "None"
        return (
            f"{self.member_id} | {self.name:<20} | "
            f"Borrowed ({self.borrowed_count}/{type(self).borrow_limit}): {borrowed} | "
            f"Fine: Rs. {self._fine_balance:.2f}"
        )

class Library:
    default_loan_days = 14
    fine_per_day = 5.0

    def __init__(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Library name cannot be empty.")
        self.name = name
        self.catalog = {}
        self.members = {}
        self.active_loans = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if not isinstance(days, int) or not 1 <= days <= 90:
            raise ValueError("Loan period must be a whole number from 1 to 90 days.")
        cls.default_loan_days = days

    @classmethod
    def calculate_due_day(cls, issue_day):
        return issue_day + cls.default_loan_days

    @classmethod
    def calculate_late_fine(cls, due_day, return_day):
        late_days = return_day - due_day
        if late_days < 0:
            late_days = 0
        return {"late_days": late_days, "fine": round(late_days * cls.fine_per_day, 2)}

    def _loan_key(self, member_id, isbn):
        return f"{member_id.strip().upper()}|{str(isbn).strip().upper()}"

    def log(self, message):
        self.transactions.append(message)

    def add_book(self, book):
        if book.isbn in self.catalog:
            raise DuplicateRecordError(
                f"Book with ISBN {book.isbn} already exists in the catalog."
            )
        self.catalog[book.isbn] = book
        self.log(f"Book added: {book.title} (ISBN {book.isbn})")

    def register_member(self, member):
        if member.member_id in self.members:
            raise DuplicateRecordError(
                f"Member ID {member.member_id} is already registered."
            )
        self.members[member.member_id] = member
        self.log(f"Member registered: {member.name} ({member.member_id})")

    def find_book(self, isbn):
        book = self.catalog.get(str(isbn).strip().upper())
        if book is None:
            raise RecordNotFoundError(f"No book found with ISBN {str(isbn).strip().upper()}.")
        return book

    def find_member(self, member_id):
        member = self.members.get(member_id.strip().upper())
        if member is None:
            raise RecordNotFoundError(f"No member found with ID {member_id.strip().upper()}.")
        return member

    def search_books(self, query):
        term = query.strip().lower()
        if not term:
            raise ValueError("Search query cannot be empty.")
        matches = []
        for book in self.catalog.values():
            if term in book.title.lower() or term in book.author.lower():
                matches.append(book)
        return matches

    def issue_book(self, member_id, isbn, issue_day=None):
        member = self.find_member(member_id)
        book = self.find_book(isbn)
        key = self._loan_key(member.member_id, book.isbn)
        if key in self.active_loans:
            raise LibraryError(f"{member.name} already has a copy of '{book.title}'.")
        if not member.can_borrow():
            raise BorrowLimitExceededError(
                f"{member.name} has reached the borrowing limit of "
                f"{type(member).borrow_limit} book(s)."
            )
        if not book.is_available:
            raise BookUnavailableError(f"'{book.title}' is currently unavailable.")

        issued_on = 1 if issue_day is None else issue_day
        if issued_on < 1:
            raise ValueError("Issue day must be a positive whole number.")
        due_on = type(self).calculate_due_day(issued_on)
        book.checkout_copy()
        member.add_borrowed(book.isbn)
        loan = {
            "member_id": member.member_id,
            "isbn": book.isbn,
            "title": book.title,
            "issue_day": issued_on,
            "due_day": due_on,
        }
        self.active_loans[key] = loan
        self.log(
            f"Issued: '{book.title}' to {member.name} on day {issued_on} "
            f"(due day {due_on})"
        )
        return loan

    def return_book(self, member_id, isbn, return_day=None):
        member = self.find_member(member_id)
        book = self.find_book(isbn)
        key = self._loan_key(member.member_id, book.isbn)
        loan = self.active_loans.get(key)
        if loan is None:
            raise LoanNotFoundError(
                f"No active loan for '{book.title}' under {member.name}."
            )
        returned_on = loan["due_day"] if return_day is None else return_day
        if returned_on < 1:
            raise ValueError("Return day must be a positive whole number.")
        fine_info = type(self).calculate_late_fine(loan["due_day"], returned_on)
        late_days = fine_info["late_days"]
        fine = fine_info["fine"]
        book.return_copy()
        member.remove_borrowed(book.isbn)
        if fine > 0:
            member.add_fine(fine)
        del self.active_loans[key]
        result = {
            "member_id": loan["member_id"],
            "isbn": loan["isbn"],
            "title": loan["title"],
            "issue_day": loan["issue_day"],
            "due_day": loan["due_day"],
            "return_day": returned_on,
            "late_days": late_days,
            "fine": fine,
        }
        if late_days:
            self.log(
                f"Returned: '{book.title}' by {member.name} on day "
                f"{returned_on} | late by {late_days} day(s) | fine Rs. {fine:.2f}"
            )
        else:
            self.log(
                f"Returned: '{book.title}' by {member.name} on day "
                f"{returned_on} | on time"
            )
        return result

    def list_books(self):
        return list(self.catalog.values())

    def list_members(self):
        return list(self.members.values())

    def list_loans(self):
        return list(self.active_loans.values())

    def show_transactions(self):
        print(f"\nTransaction log for {self.name}:")
        if not self.transactions:
            print("  No transactions recorded yet.")
            return
        for index, message in enumerate(self.transactions, start=1):
            print(f"  {index:>2}. {message}")

MENU = """
================ LIBRARY MANAGEMENT SYSTEM ================
1. Add book
2. Register member
3. Search books by title or author
4. Issue book
5. Return book
6. Pay member fine
7. View catalog
8. View members
9. View active loans
10. View transaction log
11. Change default loan days
0. Exit
==========================================================
"""

def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")

def read_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and int(raw) > 0:
            return int(raw)
        print("Enter a positive whole number.")

def parse_positive_amount(raw):
    cleaned = raw.strip().replace(",", "")
    if not cleaned or len(cleaned) > 15:
        return None
    whole, dot, fraction = cleaned.partition(".")
    if dot == "":
        if not whole.isdigit():
            return None
        amount = float(whole)
    else:
        if "." in fraction or (not whole and not fraction):
            return None
        if (whole and not whole.isdigit()) or (fraction and not fraction.isdigit()):
            return None
        amount = float(cleaned)
    if amount <= 0:
        return None
    return amount

def show_catalog(library):
    books = library.list_books()
    if not books:
        print("\nThe catalog is empty.")
        return
    print(f"\nCatalog ({len(books)} title(s)):")
    print("-" * 92)
    for book in books:
        print(book)
    print("-" * 92)

def show_members(library):
    members = library.list_members()
    if not members:
        print("\nNo members are registered.")
        return
    print(f"\nRegistered members ({len(members)}):")
    print("-" * 110)
    for member in members:
        print(member)
    print("-" * 110)

def show_loans(library):
    loans = library.list_loans()
    if not loans:
        print("\nNo active loans.")
        return
    print(f"\nActive loans ({len(loans)}):")
    print("-" * 92)
    for loan in loans:
        print(
            f"{loan['member_id']:<8}{loan['isbn']:<16}{loan['title']:<30}"
            f"issued day {loan['issue_day']} | due day {loan['due_day']}"
        )
    print("-" * 92)

def add_book_cli(library):
    isbn = read_non_empty("ISBN (10 or 13 digits, hyphens allowed): ")
    title = read_non_empty("Title: ")
    author = read_non_empty("Author: ")
    copies = read_positive_int("Number of copies: ")
    library.add_book(Book(isbn, title, author, copies))
    print(f"Book added successfully: {title.strip()}")

def register_member_cli(library):
    member_id = read_non_empty("Member ID: ")
    name = read_non_empty("Member name: ")
    library.register_member(Member(member_id, name))
    print(f"Member registered successfully: {name.strip()} ({member_id.strip().upper()})")

def search_books_cli(library):
    query = read_non_empty("Search by title or author: ")
    results = library.search_books(query)
    if not results:
        print(f"No books matched '{query}'.")
        return
    print(f"\nFound {len(results)} book(s):")
    for book in results:
        print(f"  {book}")

def issue_book_cli(library):
    member_id = read_non_empty("Member ID: ")
    isbn = read_non_empty("Book ISBN: ")
    issue_day = read_positive_int("Issue day number: ")
    loan = library.issue_book(member_id, isbn, issue_day)
    print(f"'{loan['title']}' issued to {loan['member_id']}.")
    print(
        f"  Issue day: {loan['issue_day']} | Due day: {loan['due_day']}"
    )

def return_book_cli(library):
    member_id = read_non_empty("Member ID: ")
    isbn = read_non_empty("Book ISBN: ")
    return_day = read_positive_int("Return day number: ")
    result = library.return_book(member_id, isbn, return_day)
    print(f"'{result['title']}' returned by {result['member_id']}.")
    print(
        f"  Return day: {result['return_day']} | Late days: {result['late_days']} "
        f"| Fine: Rs. {result['fine']:.2f}"
    )

def pay_fine_cli(library):
    member_id = read_non_empty("Member ID: ")
    member = library.find_member(member_id)
    print(f"Outstanding fine for {member.name}: Rs. {member.fine_balance:.2f}")
    if member.fine_balance == 0:
        print("No fine is due.")
        return
    raw = input("Payment amount (press Enter to pay the full fine): ").strip()
    if raw == "":
        amount = member.fine_balance
    else:
        amount = parse_positive_amount(raw)
        if amount is None:
            print("Invalid payment amount.")
            return
    if amount > member.fine_balance:
        print(
            f"Payment exceeds outstanding fine of Rs. {member.fine_balance:.2f}."
        )
        return
    remaining = member.pay_fine(amount)
    library.log(f"Fine paid by {member.name}: Rs. {amount:.2f} (remaining Rs. {remaining:.2f})")
    print(f"Payment received. Remaining fine: Rs. {remaining:.2f}")

def change_loan_days_cli(library):
    print(f"Current default loan period: {type(library).default_loan_days} day(s)")
    days = read_positive_int("New default loan period (1-90 days): ")
    type(library).set_default_loan_days(days)
    library.log(f"Default loan period changed to {type(library).default_loan_days} day(s)")
    print(f"Default loan period updated to {type(library).default_loan_days} day(s).")

def interactive_menu():
    library = Library("Central Campus Library")
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                add_book_cli(library)
            elif choice == "2":
                register_member_cli(library)
            elif choice == "3":
                search_books_cli(library)
            elif choice == "4":
                issue_book_cli(library)
            elif choice == "5":
                return_book_cli(library)
            elif choice == "6":
                pay_fine_cli(library)
            elif choice == "7":
                show_catalog(library)
            elif choice == "8":
                show_members(library)
            elif choice == "9":
                show_loans(library)
            elif choice == "10":
                library.show_transactions()
            elif choice == "11":
                change_loan_days_cli(library)
            elif choice == "0":
                print("Thank you for using the library management system. Goodbye!")
                break
            else:
                print("Invalid choice. Enter a number from 0 to 11.")
        except (LibraryError, ValueError) as error:
            print(f"Error: {error}")

def main():
    interactive_menu()

if __name__ == "__main__":
    main()
