class Book:
    def __init__(self, title, author, year):
        if not isinstance(year, int) or year <= 0:
            raise ValueError("Year must be a positive integer")
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            print(f"{self.title} is already checked out")
        else:
            self.checked_out = True

    def return_book(self):
        self.checked_out = False

    def __repr__(self):
        status = "Checked out" if self.checked_out else "Available"
        return f"{self.title} by {self.author} ({status})"


class EBook(Book):
    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size_mb = file_size_mb
        self.checkouts = 0

    # ebooks can be checked out by more than one person, so use a counter
    def check_out(self):
        self.checkouts += 1

    def return_book(self):
        if self.checkouts > 0:
            self.checkouts -= 1

    def __repr__(self):
        return f"{self.title} by {self.author} ({self.file_size_mb} MB, {self.checkouts} checked out)"


class Catalog:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_by_author(self, author):
        results = []
        for book in self.books:
            if book.author.lower() == author.lower():
                results.append(book)
        return results

    def search_by_title(self, keyword):
        results = []
        for book in self.books:
            if keyword.lower() in book.title.lower():
                results.append(book)
        return results

    def get_available(self):
        available = []
        for book in self.books:
            if not book.checked_out:
                available.append(book)
        return available

    def summary(self):
        print(f"\nCatalog: {len(self.books)} books, {len(self.get_available())} available")
        for book in self.books:
            print(f"  {book}")


# Testing
catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

results = catalog.search_by_title("python")
print(results)

catalog.books[0].check_out()
available = catalog.get_available()
print(f"Available: {len(available)} books")

catalog.books[2].check_out()
catalog.books[2].check_out()

catalog.summary()
