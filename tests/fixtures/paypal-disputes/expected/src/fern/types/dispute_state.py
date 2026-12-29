

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeState(enum.StrEnum):
    """
    The user specific state of the dispute, could vary between parties during the dispute lifecycle.
    """

    OPEN_INQUIRIES = "OPEN_INQUIRIES"
    REQUIRED_ACTION = "REQUIRED_ACTION"
    REQUIRED_OTHER_PARTY_ACTION = "REQUIRED_OTHER_PARTY_ACTION"
    UNDER_PAYPAL_REVIEW = "UNDER_PAYPAL_REVIEW"
    APPEALABLE = "APPEALABLE"
    RESOLVED = "RESOLVED"

    def visit(
        self,
        open_inquiries: typing.Callable[[], T_Result],
        required_action: typing.Callable[[], T_Result],
        required_other_party_action: typing.Callable[[], T_Result],
        under_paypal_review: typing.Callable[[], T_Result],
        appealable: typing.Callable[[], T_Result],
        resolved: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeState.OPEN_INQUIRIES:
            return open_inquiries()
        if self is DisputeState.REQUIRED_ACTION:
            return required_action()
        if self is DisputeState.REQUIRED_OTHER_PARTY_ACTION:
            return required_other_party_action()
        if self is DisputeState.UNDER_PAYPAL_REVIEW:
            return under_paypal_review()
        if self is DisputeState.APPEALABLE:
            return appealable()
        if self is DisputeState.RESOLVED:
            return resolved()
