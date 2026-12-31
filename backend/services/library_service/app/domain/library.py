from collections.abc import Callable

from shared.errors import Problem

Embed = Callable[[list[str]], list[list[float]]]


def check_capacity(count: int) -> None:
    if count >= 100:
        raise Problem(409, "library_full", "Remove a document to free up space.")
