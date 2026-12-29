

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationCreateAttributesIneligibleForFundingReason(enum.StrEnum):
    """
    If the declaration is ineligible, the reason why.
    """

    DUPLICATE_DECLARATION = "duplicate_declaration"

    def visit(self, duplicate_declaration: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeclarationCreateAttributesIneligibleForFundingReason.DUPLICATE_DECLARATION:
            return duplicate_declaration()
