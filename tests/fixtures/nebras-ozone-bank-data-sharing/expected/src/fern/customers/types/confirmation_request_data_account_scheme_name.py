

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ConfirmationRequestDataAccountSchemeName(enum.StrEnum):
    """
    Name of the identification scheme for the account. Encoded with allowable values published in an external list.
    """

    IBAN = "IBAN"

    def visit(self, iban: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConfirmationRequestDataAccountSchemeName.IBAN:
            return iban()
