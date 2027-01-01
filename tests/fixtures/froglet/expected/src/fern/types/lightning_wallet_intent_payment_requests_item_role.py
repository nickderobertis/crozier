

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LightningWalletIntentPaymentRequestsItemRole(enum.StrEnum):
    BASE_FEE = "base_fee"
    SUCCESS_FEE = "success_fee"

    def visit(self, base_fee: typing.Callable[[], T_Result], success_fee: typing.Callable[[], T_Result]) -> T_Result:
        if self is LightningWalletIntentPaymentRequestsItemRole.BASE_FEE:
            return base_fee()
        if self is LightningWalletIntentPaymentRequestsItemRole.SUCCESS_FEE:
            return success_fee()
