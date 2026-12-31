

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EligibilityResponseReasonCode(enum.StrEnum):
    """
    Machine-readable code for the gate that drove the suggestion
    """

    NO_EXISTING_CASE = "NO_EXISTING_CASE"
    MARITAL_STATUS_CHANGED = "MARITAL_STATUS_CHANGED"
    RECENTLY_CLOSED = "RECENTLY_CLOSED"
    NO_RECENT_DECISION = "NO_RECENT_DECISION"
    ONGOING_APPLICATION = "ONGOING_APPLICATION"
    EXISTING_CASE = "EXISTING_CASE"
    ALL_TYPES_TEST = "ALL_TYPES_TEST"

    def visit(
        self,
        no_existing_case: typing.Callable[[], T_Result],
        marital_status_changed: typing.Callable[[], T_Result],
        recently_closed: typing.Callable[[], T_Result],
        no_recent_decision: typing.Callable[[], T_Result],
        ongoing_application: typing.Callable[[], T_Result],
        existing_case: typing.Callable[[], T_Result],
        all_types_test: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EligibilityResponseReasonCode.NO_EXISTING_CASE:
            return no_existing_case()
        if self is EligibilityResponseReasonCode.MARITAL_STATUS_CHANGED:
            return marital_status_changed()
        if self is EligibilityResponseReasonCode.RECENTLY_CLOSED:
            return recently_closed()
        if self is EligibilityResponseReasonCode.NO_RECENT_DECISION:
            return no_recent_decision()
        if self is EligibilityResponseReasonCode.ONGOING_APPLICATION:
            return ongoing_application()
        if self is EligibilityResponseReasonCode.EXISTING_CASE:
            return existing_case()
        if self is EligibilityResponseReasonCode.ALL_TYPES_TEST:
            return all_types_test()
