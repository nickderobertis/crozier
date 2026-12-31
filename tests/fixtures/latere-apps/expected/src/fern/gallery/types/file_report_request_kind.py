

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class FileReportRequestKind(enum.StrEnum):
    ILLEGAL = "illegal"
    RULES = "rules"

    def visit(self, illegal: typing.Callable[[], T_Result], rules: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileReportRequestKind.ILLEGAL:
            return illegal()
        if self is FileReportRequestKind.RULES:
            return rules()
