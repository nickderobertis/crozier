

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Payeeaccountrestricted2Description(enum.StrEnum):
    PAYEE_ACCOUNT_IS_RESTRICTED = "Payee account is restricted."

    def visit(self, payee_account_is_restricted: typing.Callable[[], T_Result]) -> T_Result:
        if self is Payeeaccountrestricted2Description.PAYEE_ACCOUNT_IS_RESTRICTED:
            return payee_account_is_restricted()
