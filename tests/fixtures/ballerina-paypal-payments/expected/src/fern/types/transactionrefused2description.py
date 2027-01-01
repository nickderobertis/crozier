

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Transactionrefused2Description(enum.StrEnum):
    PAY_PALS_INTERNAL_CONTROLS_PREVENT_AUTHORIZATION_FROM_BEING_CAPTURED = (
        "PayPal's internal controls prevent authorization from being captured."
    )

    def visit(
        self, pay_pals_internal_controls_prevent_authorization_from_being_captured: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is Transactionrefused2Description.PAY_PALS_INTERNAL_CONTROLS_PREVENT_AUTHORIZATION_FROM_BEING_CAPTURED:
            return pay_pals_internal_controls_prevent_authorization_from_being_captured()
