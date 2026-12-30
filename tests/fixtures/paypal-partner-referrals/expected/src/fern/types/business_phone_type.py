

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessPhoneType(enum.StrEnum):
    """
    The type of phone number provided. For example, home, work, or mobile.
    """

    CUSTOMER_SERVICE = "CUSTOMER_SERVICE"
    BUSINESS = "BUSINESS"

    def visit(
        self, customer_service: typing.Callable[[], T_Result], business: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is BusinessPhoneType.CUSTOMER_SERVICE:
            return customer_service()
        if self is BusinessPhoneType.BUSINESS:
            return business()
