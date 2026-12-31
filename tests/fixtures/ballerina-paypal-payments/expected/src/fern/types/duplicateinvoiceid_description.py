

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DuplicateinvoiceidDescription(enum.StrEnum):
    REQUESTED_INVOICE_ID_HAS_BEEN_PREVIOUSLY_CAPTURED_POSSIBLE_DUPLICATE_TRANSACTION = (
        "Requested invoice_id has been previously captured. Possible duplicate transaction."
    )

    def visit(
        self,
        requested_invoice_id_has_been_previously_captured_possible_duplicate_transaction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is DuplicateinvoiceidDescription.REQUESTED_INVOICE_ID_HAS_BEEN_PREVIOUSLY_CAPTURED_POSSIBLE_DUPLICATE_TRANSACTION
        ):
            return requested_invoice_id_has_been_previously_captured_possible_duplicate_transaction()
