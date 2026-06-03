"""Feature 4 — List the books a member currently has on loan.

Owner: Salvador Muñoz
"""

from storage import find_by_id


def member_loans(data, member_id):
    """Return the books a member currently holds.

    Args:
        data: the library state dict.
        member_id: id of the member to look up.

    Returns:
        A list of book dicts ({"id", "title"}) the member has on loan.
        Empty list if the member holds nothing.

    Raises:
        ValueError: if the member is unknown.
    """
    if find_by_id(data["members"], member_id) is None:
        raise ValueError(f"Member '{member_id}' does not exist.")

    held = []
    for loan in data["loans"]:
        if loan["member_id"] == member_id:
            book = find_by_id(data["books"], loan["book_id"])
            if book is not None:
                held.append(book)
    return held
