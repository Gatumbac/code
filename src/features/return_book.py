"""Feature 3 — Return a book.

Owner: Gabriel Tumbaco

Mark a borrowed book as available again by removing its active loan.
"""


def return_book(data, book_id):
    """Return a book that is currently on loan.

    Args:
        data: the library state dict.
        book_id: id of the book being returned.

    Returns:
        The loan dict that was removed.

    Raises:
        ValueError: if the book is not currently on loan.
    """
    for loan in data["loans"]:
        if loan["book_id"] == book_id:
            data["loans"].remove(loan)
            return loan

    raise ValueError(f"Book '{book_id}' is not on loan.")
