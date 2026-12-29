

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Decision(enum.StrEnum):
    PASS = "pass"
    BORDERLINE = "borderline"
    REJECT = "reject"

    def visit(
        self,
        pass_: typing.Callable[[], T_Result],
        borderline: typing.Callable[[], T_Result],
        reject: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Decision.PASS:
            return pass_()
        if self is Decision.BORDERLINE:
            return borderline()
        if self is Decision.REJECT:
            return reject()
