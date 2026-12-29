

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsChannelType(enum.StrEnum):
    """
    The channel through which the transaction is being conducted
    """

    E_COMMERCE = "ECommerce"
    IN_STORE = "InStore"
    IN_APP = "InApp"
    TELEPHONE = "Telephone"
    MAIL = "Mail"
    RECURRING_PAYMENT = "RecurringPayment"
    OTHER = "Other"

    def visit(
        self,
        e_commerce: typing.Callable[[], T_Result],
        in_store: typing.Callable[[], T_Result],
        in_app: typing.Callable[[], T_Result],
        telephone: typing.Callable[[], T_Result],
        mail: typing.Callable[[], T_Result],
        recurring_payment: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionIndicatorsChannelType.E_COMMERCE:
            return e_commerce()
        if self is AeTransactionIndicatorsChannelType.IN_STORE:
            return in_store()
        if self is AeTransactionIndicatorsChannelType.IN_APP:
            return in_app()
        if self is AeTransactionIndicatorsChannelType.TELEPHONE:
            return telephone()
        if self is AeTransactionIndicatorsChannelType.MAIL:
            return mail()
        if self is AeTransactionIndicatorsChannelType.RECURRING_PAYMENT:
            return recurring_payment()
        if self is AeTransactionIndicatorsChannelType.OTHER:
            return other()
