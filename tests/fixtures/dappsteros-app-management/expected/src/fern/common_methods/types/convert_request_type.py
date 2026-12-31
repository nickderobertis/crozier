

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ConvertRequestType(enum.StrEnum):
    APPFILE = "appfile"

    def visit(self, appfile: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConvertRequestType.APPFILE:
            return appfile()
