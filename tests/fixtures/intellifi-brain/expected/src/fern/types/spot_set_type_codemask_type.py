

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeCodemaskType(enum.StrEnum):
    """
    Spot set type `codemask`; Matches all Items that return true as a result of using the following equation ((Item.code & Item.mask) == (Set.code & Set.mask)).
    """

    CODEMASK = "codemask"

    def visit(self, codemask: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeCodemaskType.CODEMASK:
            return codemask()
