

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeCreditLineCreditType(enum.StrEnum):
    """
    Type of credit line provided to the account. The enumerations values are defined as follows.

    - Available: The amount of credit limit available to the account holder
    - Credit: The amount of a credit limit that has been agreed with the account holder
    - Emergency: The amount of an arranged lending limit that can be borrowed on top of pre-agreed lending, that has been agreed with the account holder
    - Pre-Agreed: The amount of an arranged lending limit that has been agreed with the account holder
    - Temporary: The amount of a temporary lending limit that has been agreed with the account holder
    """

    AVAILABLE = "Available"
    CREDIT = "Credit"
    EMERGENCY = "Emergency"
    PRE_AGREED = "Pre-Agreed"
    TEMPORARY = "Temporary"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        credit: typing.Callable[[], T_Result],
        emergency: typing.Callable[[], T_Result],
        pre_agreed: typing.Callable[[], T_Result],
        temporary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeCreditLineCreditType.AVAILABLE:
            return available()
        if self is CbuaeCreditLineCreditType.CREDIT:
            return credit()
        if self is CbuaeCreditLineCreditType.EMERGENCY:
            return emergency()
        if self is CbuaeCreditLineCreditType.PRE_AGREED:
            return pre_agreed()
        if self is CbuaeCreditLineCreditType.TEMPORARY:
            return temporary()
