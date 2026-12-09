

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkedCrsType(enum.StrEnum):
    LINK = "Link"

    def visit(self, link: typing.Callable[[], T_Result]) -> T_Result:
        if self is LinkedCrsType.LINK:
            return link()
