

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentResultsReportInferredOutcome(enum.StrEnum):
    """
    Outcome of the experiment as inferred by the Optimizely system upon the evaluation of variations that may or may not have reached statistical significance.
    """

    WIN = "win"
    LOSS = "loss"
    INCONCLUSIVE = "inconclusive"

    def visit(
        self,
        win: typing.Callable[[], T_Result],
        loss: typing.Callable[[], T_Result],
        inconclusive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentResultsReportInferredOutcome.WIN:
            return win()
        if self is ExperimentResultsReportInferredOutcome.LOSS:
            return loss()
        if self is ExperimentResultsReportInferredOutcome.INCONCLUSIVE:
            return inconclusive()
