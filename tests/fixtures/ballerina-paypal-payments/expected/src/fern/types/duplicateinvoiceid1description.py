

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Duplicateinvoiceid1Description(enum.StrEnum):
    INVOICE_ID_WAS_PREVIOUSLY_USED_TO_REFUND_A_CAPTURE = "Invoice ID was previously used to refund a capture."

    def visit(self, invoice_id_was_previously_used_to_refund_a_capture: typing.Callable[[], T_Result]) -> T_Result:
        if self is Duplicateinvoiceid1Description.INVOICE_ID_WAS_PREVIOUSLY_USED_TO_REFUND_A_CAPTURE:
            return invoice_id_was_previously_used_to_refund_a_capture()
