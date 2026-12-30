

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultDecisionStoreReconciliationsItemBaselineState(enum.StrEnum):
    ESTABLISHED = "established"
    UNKNOWN = "unknown"
    NOT_ESTABLISHED = "not_established"

    def visit(
        self,
        established: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        not_established: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultDecisionStoreReconciliationsItemBaselineState.ESTABLISHED:
            return established()
        if self is StatusResultDecisionStoreReconciliationsItemBaselineState.UNKNOWN:
            return unknown()
        if self is StatusResultDecisionStoreReconciliationsItemBaselineState.NOT_ESTABLISHED:
            return not_established()
