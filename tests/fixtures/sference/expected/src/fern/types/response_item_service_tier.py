

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseItemServiceTier(enum.StrEnum):
    """
    Tier the request was served at.
    """

    DEFAULT = "default"
    FLEX = "flex"

    def visit(self, default: typing.Callable[[], T_Result], flex: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResponseItemServiceTier.DEFAULT:
            return default()
        if self is ResponseItemServiceTier.FLEX:
            return flex()
