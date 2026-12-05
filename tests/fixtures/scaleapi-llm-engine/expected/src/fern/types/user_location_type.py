

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserLocationType(enum.StrEnum):
    """
    The type of location approximation. Always `approximate`.
    """

    APPROXIMATE = "approximate"

    def visit(self, approximate: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserLocationType.APPROXIMATE:
            return approximate()
