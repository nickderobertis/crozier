

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAssetsVenomTransitionOutcome(enum.StrEnum):
    """
    Whether the objective is reached or not. REQUIRED.
    """

    OUTCOME_UNKNOWN = "OUTCOME_UNKNOWN"
    OUTCOME_SUCCESS = "OUTCOME_SUCCESS"
    OUTCOME_FAILED = "OUTCOME_FAILED"
    OUTCOME_INFEASIBLE = "OUTCOME_INFEASIBLE"
    OUTCOME_NOT_REQUESTED = "OUTCOME_NOT_REQUESTED"
    OUTCOME_PENDING = "OUTCOME_PENDING"

    def visit(
        self,
        outcome_unknown: typing.Callable[[], T_Result],
        outcome_success: typing.Callable[[], T_Result],
        outcome_failed: typing.Callable[[], T_Result],
        outcome_infeasible: typing.Callable[[], T_Result],
        outcome_not_requested: typing.Callable[[], T_Result],
        outcome_pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_UNKNOWN:
            return outcome_unknown()
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_SUCCESS:
            return outcome_success()
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_FAILED:
            return outcome_failed()
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_INFEASIBLE:
            return outcome_infeasible()
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_NOT_REQUESTED:
            return outcome_not_requested()
        if self is VideoAssetsVenomTransitionOutcome.OUTCOME_PENDING:
            return outcome_pending()
