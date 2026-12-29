

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AchBankAccountAccountHolderType(enum.StrEnum):
    INDIVIDUAL = "individual"
    COMPANY = "company"

    def visit(self, individual: typing.Callable[[], T_Result], company: typing.Callable[[], T_Result]) -> T_Result:
        if self is AchBankAccountAccountHolderType.INDIVIDUAL:
            return individual()
        if self is AchBankAccountAccountHolderType.COMPANY:
            return company()
