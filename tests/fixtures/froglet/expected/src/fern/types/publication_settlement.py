

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationSettlement(enum.StrEnum):
    """
    Authoring-level settlement intent. The provider maps this to the exact method in the signed offer; it is not itself a Kernel settlement method identifier.
    """

    NONE = "none"
    LIGHTNING = "lightning"
    STRIPE = "stripe"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        lightning: typing.Callable[[], T_Result],
        stripe: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicationSettlement.NONE:
            return none()
        if self is PublicationSettlement.LIGHTNING:
            return lightning()
        if self is PublicationSettlement.STRIPE:
            return stripe()
