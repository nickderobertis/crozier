

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusSep31(enum.StrEnum):
    """
    Possible status value for SEP-31 transactions
    """

    INCOMPLETE = "incomplete"
    COMPLETED = "completed"
    REFUNDED = "refunded"
    EXPIRED = "expired"
    ERROR = "error"
    PENDING_STELLAR = "pending_stellar"
    PENDING_EXTERNAL = "pending_external"
    PENDING_SENDER = "pending_sender"
    PENDING_RECEIVER = "pending_receiver"
    PENDING_TRANSACTION_INFO_UPDATE = "pending_transaction_info_update"
    PENDING_CUSTOMER_INFO_UPDATE = "pending_customer_info_update"

    def visit(
        self,
        incomplete: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        refunded: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        pending_stellar: typing.Callable[[], T_Result],
        pending_external: typing.Callable[[], T_Result],
        pending_sender: typing.Callable[[], T_Result],
        pending_receiver: typing.Callable[[], T_Result],
        pending_transaction_info_update: typing.Callable[[], T_Result],
        pending_customer_info_update: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusSep31.INCOMPLETE:
            return incomplete()
        if self is StatusSep31.COMPLETED:
            return completed()
        if self is StatusSep31.REFUNDED:
            return refunded()
        if self is StatusSep31.EXPIRED:
            return expired()
        if self is StatusSep31.ERROR:
            return error()
        if self is StatusSep31.PENDING_STELLAR:
            return pending_stellar()
        if self is StatusSep31.PENDING_EXTERNAL:
            return pending_external()
        if self is StatusSep31.PENDING_SENDER:
            return pending_sender()
        if self is StatusSep31.PENDING_RECEIVER:
            return pending_receiver()
        if self is StatusSep31.PENDING_TRANSACTION_INFO_UPDATE:
            return pending_transaction_info_update()
        if self is StatusSep31.PENDING_CUSTOMER_INFO_UPDATE:
            return pending_customer_info_update()
