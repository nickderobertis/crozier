

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GraphSystemSettingsRequestGraphOomAction(enum.StrEnum):
    ERROR = "error"
    READONLY = "readonly"
    READ_ONLY = "read_only"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        readonly: typing.Callable[[], T_Result],
        read_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GraphSystemSettingsRequestGraphOomAction.ERROR:
            return error()
        if self is GraphSystemSettingsRequestGraphOomAction.READONLY:
            return readonly()
        if self is GraphSystemSettingsRequestGraphOomAction.READ_ONLY:
            return read_only()
