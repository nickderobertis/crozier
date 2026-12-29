

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionInfoAction(enum.StrEnum):
    """
    The action for which the evidence was requested or submitted.
    """

    ACKNOWLEDGE_RETURN_ITEM = "ACKNOWLEDGE_RETURN_ITEM"
    ACCEPT_CLAIM = "ACCEPT_CLAIM"
    PROVIDE_EVIDENCE = "PROVIDE_EVIDENCE"
    APPEAL = "APPEAL"
    CANCEL = "CANCEL"
    CHANGE_REASON = "CHANGE_REASON"
    ESCALATE = "ESCALATE"

    def visit(
        self,
        acknowledge_return_item: typing.Callable[[], T_Result],
        accept_claim: typing.Callable[[], T_Result],
        provide_evidence: typing.Callable[[], T_Result],
        appeal: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        change_reason: typing.Callable[[], T_Result],
        escalate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionInfoAction.ACKNOWLEDGE_RETURN_ITEM:
            return acknowledge_return_item()
        if self is ActionInfoAction.ACCEPT_CLAIM:
            return accept_claim()
        if self is ActionInfoAction.PROVIDE_EVIDENCE:
            return provide_evidence()
        if self is ActionInfoAction.APPEAL:
            return appeal()
        if self is ActionInfoAction.CANCEL:
            return cancel()
        if self is ActionInfoAction.CHANGE_REASON:
            return change_reason()
        if self is ActionInfoAction.ESCALATE:
            return escalate()
