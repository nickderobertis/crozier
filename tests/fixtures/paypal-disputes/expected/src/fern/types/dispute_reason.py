

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeReason(enum.StrEnum):
    """
    The reason for the item-level dispute. For information about the required information for each dispute reason and associated evidence type, see <a href="/docs/integration/direct/customer-disputes/integration-guide/#dispute-reasons">dispute reasons</a>.
    """

    MERCHANDISE_OR_SERVICE_NOT_RECEIVED = "MERCHANDISE_OR_SERVICE_NOT_RECEIVED"
    MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED = "MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED"
    UNAUTHORISED = "UNAUTHORISED"
    CREDIT_NOT_PROCESSED = "CREDIT_NOT_PROCESSED"
    DUPLICATE_TRANSACTION = "DUPLICATE_TRANSACTION"
    INCORRECT_AMOUNT = "INCORRECT_AMOUNT"
    PAYMENT_BY_OTHER_MEANS = "PAYMENT_BY_OTHER_MEANS"
    CANCELED_RECURRING_BILLING = "CANCELED_RECURRING_BILLING"
    PROBLEM_WITH_REMITTANCE = "PROBLEM_WITH_REMITTANCE"
    OTHER = "OTHER"

    def visit(
        self,
        merchandise_or_service_not_received: typing.Callable[[], T_Result],
        merchandise_or_service_not_as_described: typing.Callable[[], T_Result],
        unauthorised: typing.Callable[[], T_Result],
        credit_not_processed: typing.Callable[[], T_Result],
        duplicate_transaction: typing.Callable[[], T_Result],
        incorrect_amount: typing.Callable[[], T_Result],
        payment_by_other_means: typing.Callable[[], T_Result],
        canceled_recurring_billing: typing.Callable[[], T_Result],
        problem_with_remittance: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeReason.MERCHANDISE_OR_SERVICE_NOT_RECEIVED:
            return merchandise_or_service_not_received()
        if self is DisputeReason.MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED:
            return merchandise_or_service_not_as_described()
        if self is DisputeReason.UNAUTHORISED:
            return unauthorised()
        if self is DisputeReason.CREDIT_NOT_PROCESSED:
            return credit_not_processed()
        if self is DisputeReason.DUPLICATE_TRANSACTION:
            return duplicate_transaction()
        if self is DisputeReason.INCORRECT_AMOUNT:
            return incorrect_amount()
        if self is DisputeReason.PAYMENT_BY_OTHER_MEANS:
            return payment_by_other_means()
        if self is DisputeReason.CANCELED_RECURRING_BILLING:
            return canceled_recurring_billing()
        if self is DisputeReason.PROBLEM_WITH_REMITTANCE:
            return problem_with_remittance()
        if self is DisputeReason.OTHER:
            return other()
