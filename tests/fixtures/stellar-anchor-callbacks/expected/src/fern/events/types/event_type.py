

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EventType(enum.StrEnum):
    """
    The transaction event type. Can be one of the following:
    - `transaction_created` - a transaction was created through the SEP endpoints. The payload is in the `transaction` field.
    - `transaction_status_changed` - the status of a transaction has changed. The payload is in the `transaction` field.
    - `quote_created` - a quote was created via the SEP38 API. The payload is in the `quote` field.
    """

    TRANSACTION_CREATED = "transaction_created"
    TRANSACTION_STATUS_CHANGED = "transaction_status_changed"
    QUOTE_CREATED = "quote_created"
    CUSTOMER_UPDATED = "customer_updated"

    def visit(
        self,
        transaction_created: typing.Callable[[], T_Result],
        transaction_status_changed: typing.Callable[[], T_Result],
        quote_created: typing.Callable[[], T_Result],
        customer_updated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventType.TRANSACTION_CREATED:
            return transaction_created()
        if self is EventType.TRANSACTION_STATUS_CHANGED:
            return transaction_status_changed()
        if self is EventType.QUOTE_CREATED:
            return quote_created()
        if self is EventType.CUSTOMER_UPDATED:
            return customer_updated()
