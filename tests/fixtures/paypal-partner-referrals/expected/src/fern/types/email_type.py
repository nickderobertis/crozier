

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmailType(enum.StrEnum):
    """
    The role of the email address.
    """

    CUSTOMER_SERVICE = "CUSTOMER_SERVICE"

    def visit(self, customer_service: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmailType.CUSTOMER_SERVICE:
            return customer_service()
