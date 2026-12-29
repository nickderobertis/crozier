

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BusinessNameType(enum.StrEnum):
    """
    Business name type
    """

    DOING_BUSINESS_AS = "DOING_BUSINESS_AS"
    LEGAL_NAME = "LEGAL_NAME"

    def visit(
        self, doing_business_as: typing.Callable[[], T_Result], legal_name: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is BusinessNameType.DOING_BUSINESS_AS:
            return doing_business_as()
        if self is BusinessNameType.LEGAL_NAME:
            return legal_name()
