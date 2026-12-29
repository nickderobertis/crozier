

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharingManagedBy(enum.StrEnum):
    """
    `you` in the personal context; `organization` in an organization's.
    """

    YOU = "you"
    ORGANIZATION = "organization"

    def visit(self, you: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharingManagedBy.YOU:
            return you()
        if self is SharingManagedBy.ORGANIZATION:
            return organization()
