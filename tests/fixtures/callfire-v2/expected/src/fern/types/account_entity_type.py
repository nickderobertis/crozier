

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountEntityType(enum.StrEnum):
    """
    ~
    """

    SP = "SP"
    COMPANY = "COMPANY"

    def visit(self, sp: typing.Callable[[], T_Result], company: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccountEntityType.SP:
            return sp()
        if self is AccountEntityType.COMPANY:
            return company()
