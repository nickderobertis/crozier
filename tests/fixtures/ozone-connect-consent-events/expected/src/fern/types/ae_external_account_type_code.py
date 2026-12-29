

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalAccountTypeCode(enum.StrEnum):
    """
    Specifies the type of account (Retail, SME or Corporate).
    """

    RETAIL = "Retail"
    SME = "SME"
    CORPORATE = "Corporate"

    def visit(
        self,
        retail: typing.Callable[[], T_Result],
        sme: typing.Callable[[], T_Result],
        corporate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeExternalAccountTypeCode.RETAIL:
            return retail()
        if self is AeExternalAccountTypeCode.SME:
            return sme()
        if self is AeExternalAccountTypeCode.CORPORATE:
            return corporate()
