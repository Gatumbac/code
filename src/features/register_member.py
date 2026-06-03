"""Feature 1 — Register a member.

Owner: Nahim Diaz

Add a member with a name and a unique identifier. A member id can be used
only once.
"""

from storage import find_by_id


def register_member(data, member_id, name):
    """Add a new member to the library.

    Args:
        data: the library state dict (with a "members" list).
        member_id: unique id for the member, e.g. "M001".
        name: the member's name.

    Returns:
        The new member dict that was added.

    Raises:
        ValueError: if the id or name is blank, or the id is already taken.
    """
    member_id = member_id.strip()
    name = name.strip()

    if not member_id:
        raise ValueError("Member id cannot be empty.")
    if not name:
        raise ValueError("Member name cannot be empty.")
    if find_by_id(data["members"], member_id) is not None:
        raise ValueError(f"Member id '{member_id}' is already registered.")

    member = {"id": member_id, "name": name}
    data["members"].append(member)
    return member
