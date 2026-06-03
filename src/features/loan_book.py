"""Feature 2 — Loan a book to a member.

Owner: Shirley Aragon

A book can only be on loan to one member at a time, and a member can hold at
most three books at once.
"""

from storage import find_by_id

MAX_BOOKS_PER_MEMBER = 3


def _is_on_loan(data, book_id):
    """True if the book currently appears in the active loans list."""
    return any(loan["book_id"] == book_id for loan in data["loans"])


def _count_member_loans(data, member_id):
    """How many books the member currently holds."""
    return sum(1 for loan in data["loans"] if loan["member_id"] == member_id)


def loan_book(data, book_id, member_id, due_date):
    """Lend a book to a member with a due date.

    Args:
        data: the library state dict.
        book_id: id of the book to lend.
        member_id: id of the borrowing member.
        due_date: ISO date string "yyyy-mm-dd" when the book is due back.

    Returns:
        The new loan dict that was added.

    Raises:
        ValueError: if the book or member is unknown, the book is already on
            loan, or the member already holds the maximum number of books.
    """
    if find_by_id(data["books"], book_id) is None:
        raise ValueError(f"Book '{book_id}' does not exist.")
    if find_by_id(data["members"], member_id) is None:
        raise ValueError(f"Member '{member_id}' does not exist.")
    if _is_on_loan(data, book_id):
        raise ValueError(f"Book '{book_id}' is already on loan.")
    if _count_member_loans(data, member_id) >= MAX_BOOKS_PER_MEMBER:
        raise ValueError(
            f"Member '{member_id}' already holds {MAX_BOOKS_PER_MEMBER} books."
        )

    loan = {"book_id": book_id, "member_id": member_id, "due_date": due_date}
    data["loans"].append(loan)
    return loan
