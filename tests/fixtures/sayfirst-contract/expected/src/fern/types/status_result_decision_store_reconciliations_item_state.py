

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultDecisionStoreReconciliationsItemState(enum.StrEnum):
    AGREES = "agrees"
    DISAGREES = "disagrees"
    CONTRADICTS = "contradicts"
    NOT_RUN = "not_run"

    def visit(
        self,
        agrees: typing.Callable[[], T_Result],
        disagrees: typing.Callable[[], T_Result],
        contradicts: typing.Callable[[], T_Result],
        not_run: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultDecisionStoreReconciliationsItemState.AGREES:
            return agrees()
        if self is StatusResultDecisionStoreReconciliationsItemState.DISAGREES:
            return disagrees()
        if self is StatusResultDecisionStoreReconciliationsItemState.CONTRADICTS:
            return contradicts()
        if self is StatusResultDecisionStoreReconciliationsItemState.NOT_RUN:
            return not_run()
