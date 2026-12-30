

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkManagedBy(enum.StrEnum):
    """
    `you` in the personal context; `organization` in an organization's.
    """

    YOU = "you"
    ORGANIZATION = "organization"

    def visit(self, you: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is NetworkManagedBy.YOU:
            return you()
        if self is NetworkManagedBy.ORGANIZATION:
            return organization()
