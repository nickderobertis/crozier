

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeListType(enum.StrEnum):
    """
    Spot set type `list`; List of items. Matches this set if Item is part of this list.
    """

    LIST = "list"

    def visit(self, list_: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeListType.LIST:
            return list_()
