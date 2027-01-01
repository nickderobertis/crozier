

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RpaTaskRequestAction(enum.StrEnum):
    """
    The RPA action — selects the Lifecare flow the robot runs
    """

    FETCH_SUPPLEMENTS = "FETCH_SUPPLEMENTS"
    WRITE_NORMBERAKNING = "WRITE_NORMBERAKNING"
    WRITE_DECISION = "WRITE_DECISION"
    WRITE_JOURNAL = "WRITE_JOURNAL"
    WRITE_DOCUMENT = "WRITE_DOCUMENT"
    WRITE_MONITORING = "WRITE_MONITORING"
    REGISTER_PAYMENT = "REGISTER_PAYMENT"

    def visit(
        self,
        fetch_supplements: typing.Callable[[], T_Result],
        write_normberakning: typing.Callable[[], T_Result],
        write_decision: typing.Callable[[], T_Result],
        write_journal: typing.Callable[[], T_Result],
        write_document: typing.Callable[[], T_Result],
        write_monitoring: typing.Callable[[], T_Result],
        register_payment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RpaTaskRequestAction.FETCH_SUPPLEMENTS:
            return fetch_supplements()
        if self is RpaTaskRequestAction.WRITE_NORMBERAKNING:
            return write_normberakning()
        if self is RpaTaskRequestAction.WRITE_DECISION:
            return write_decision()
        if self is RpaTaskRequestAction.WRITE_JOURNAL:
            return write_journal()
        if self is RpaTaskRequestAction.WRITE_DOCUMENT:
            return write_document()
        if self is RpaTaskRequestAction.WRITE_MONITORING:
            return write_monitoring()
        if self is RpaTaskRequestAction.REGISTER_PAYMENT:
            return register_payment()
