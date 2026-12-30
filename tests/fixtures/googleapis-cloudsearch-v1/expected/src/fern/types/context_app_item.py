

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextAppItem(enum.StrEnum):
    UNKNOWN_APP = "UNKNOWN_APP"
    TOPAZ = "TOPAZ"
    MOMA = "MOMA"

    def visit(
        self,
        unknown_app: typing.Callable[[], T_Result],
        topaz: typing.Callable[[], T_Result],
        moma: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextAppItem.UNKNOWN_APP:
            return unknown_app()
        if self is ContextAppItem.TOPAZ:
            return topaz()
        if self is ContextAppItem.MOMA:
            return moma()
