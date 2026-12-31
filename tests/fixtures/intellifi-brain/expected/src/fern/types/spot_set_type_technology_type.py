

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeTechnologyType(enum.StrEnum):
    """
    Spot set type `technology`; Matches Items with the same Technology as specified by this set.
    """

    TECHNOLOGY = "technology"

    def visit(self, technology: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeTechnologyType.TECHNOLOGY:
            return technology()
