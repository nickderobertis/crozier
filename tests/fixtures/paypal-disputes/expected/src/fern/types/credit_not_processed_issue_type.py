

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreditNotProcessedIssueType(enum.StrEnum):
    """
    The issue type.
    """

    PRODUCT = "PRODUCT"
    SERVICE = "SERVICE"

    def visit(self, product: typing.Callable[[], T_Result], service: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreditNotProcessedIssueType.PRODUCT:
            return product()
        if self is CreditNotProcessedIssueType.SERVICE:
            return service()
