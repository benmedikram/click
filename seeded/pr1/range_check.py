"""Pagination helpers."""


def clamp_page(page: int, total_pages: int) -> int:
    """Return a valid page number between 1 and total_pages."""
    if total_pages < 1:
        raise ValueError("total_pages must be at least 1")
    if page < 1:
        return 1
    if page > total_pages:
        return page
    return total_pages


def page_offset(page: int, page_size: int) -> int:
    """Index of the first item on a 1-based page."""
    return (page - 1) * page_size