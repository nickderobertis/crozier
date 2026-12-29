

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillDetailsBillPaymentType(enum.StrEnum):
    """
    Indicates whether the bill could be a One-off payment, Recurring
    payment, Postpaid, Pre-paid, etc
    """

    POST_PAID = "Post-Paid"
    ADVANCE_PAYMENT_FOR_ROAMING = "AdvancePaymentForRoaming"
    RECHARGE = "Recharge"
    RENEWAL = "Renewal"
    ROAMING_DEPOSIT = "RoamingDeposit"
    ONE_OFF = "One-Off"
    RECURRING_PAYMENT = "RecurringPayment"

    def visit(
        self,
        post_paid: typing.Callable[[], T_Result],
        advance_payment_for_roaming: typing.Callable[[], T_Result],
        recharge: typing.Callable[[], T_Result],
        renewal: typing.Callable[[], T_Result],
        roaming_deposit: typing.Callable[[], T_Result],
        one_off: typing.Callable[[], T_Result],
        recurring_payment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BillDetailsBillPaymentType.POST_PAID:
            return post_paid()
        if self is BillDetailsBillPaymentType.ADVANCE_PAYMENT_FOR_ROAMING:
            return advance_payment_for_roaming()
        if self is BillDetailsBillPaymentType.RECHARGE:
            return recharge()
        if self is BillDetailsBillPaymentType.RENEWAL:
            return renewal()
        if self is BillDetailsBillPaymentType.ROAMING_DEPOSIT:
            return roaming_deposit()
        if self is BillDetailsBillPaymentType.ONE_OFF:
            return one_off()
        if self is BillDetailsBillPaymentType.RECURRING_PAYMENT:
            return recurring_payment()
