

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamEventToolName(enum.StrEnum):
    LOOK_AT_PAGE = "look_at_page"

    def visit(self, look_at_page: typing.Callable[[], T_Result]) -> T_Result:
        if self is StreamEventToolName.LOOK_AT_PAGE:
            return look_at_page()
