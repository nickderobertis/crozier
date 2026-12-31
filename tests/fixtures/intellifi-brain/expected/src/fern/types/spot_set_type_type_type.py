

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeTypeType(enum.StrEnum):
    """
    Spot set type `type`; Matches Items with the same Type as specified by this set.
    """

    TYPE = "type"

    def visit(self, type: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeTypeType.TYPE:
            return type()
