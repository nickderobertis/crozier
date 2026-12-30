

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CancellationDetailsCancellationMode(enum.StrEnum):
    """
    Indicates the mode used for order cancellation.
    """

    CANCELLED_PAYPAL_BILLING_AGREEMENT = "CANCELLED_PAYPAL_BILLING_AGREEMENT"
    WEBSITE = "WEBSITE"
    PHONE = "PHONE"
    EMAIL = "EMAIL"
    WRITTEN = "WRITTEN"
    IN_PERSON = "IN_PERSON"

    def visit(
        self,
        cancelled_paypal_billing_agreement: typing.Callable[[], T_Result],
        website: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        written: typing.Callable[[], T_Result],
        in_person: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CancellationDetailsCancellationMode.CANCELLED_PAYPAL_BILLING_AGREEMENT:
            return cancelled_paypal_billing_agreement()
        if self is CancellationDetailsCancellationMode.WEBSITE:
            return website()
        if self is CancellationDetailsCancellationMode.PHONE:
            return phone()
        if self is CancellationDetailsCancellationMode.EMAIL:
            return email()
        if self is CancellationDetailsCancellationMode.WRITTEN:
            return written()
        if self is CancellationDetailsCancellationMode.IN_PERSON:
            return in_person()
