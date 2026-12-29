

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeRiskDestinationDeliveryAddressRecipientType(enum.StrEnum):
    """
    The recipient of the goods whether an individual or a corporation.
    """

    INDIVIDUAL = "Individual"
    CORPORATE = "Corporate"

    def visit(self, individual: typing.Callable[[], T_Result], corporate: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeRiskDestinationDeliveryAddressRecipientType.INDIVIDUAL:
            return individual()
        if self is AeRiskDestinationDeliveryAddressRecipientType.CORPORATE:
            return corporate()
