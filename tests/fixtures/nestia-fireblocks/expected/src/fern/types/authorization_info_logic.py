

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationInfoLogic(enum.StrEnum):
    AND = "AND"
    OR = "OR"

    def visit(self, and_: typing.Callable[[], T_Result], or_: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationInfoLogic.AND:
            return and_()
        if self is AuthorizationInfoLogic.OR:
            return or_()
