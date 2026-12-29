

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookRentalOperatorLinkedEventEvent(enum.StrEnum):
    """
    Webhook event name
    """

    RENTAL_OPERATOR_LINKED = "rental_operator.linked"

    def visit(self, rental_operator_linked: typing.Callable[[], T_Result]) -> T_Result:
        if self is WebhookRentalOperatorLinkedEventEvent.RENTAL_OPERATOR_LINKED:
            return rental_operator_linked()
