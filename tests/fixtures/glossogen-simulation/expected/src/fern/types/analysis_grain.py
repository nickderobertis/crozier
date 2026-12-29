

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalysisGrain(enum.StrEnum):
    """
    The unit of observation a query groups and aggregates over.
    """

    RUN = "run"
    ROUND = "round"
    AGENT = "agent"
    KEYED = "keyed"

    def visit(
        self,
        run: typing.Callable[[], T_Result],
        round: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        keyed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalysisGrain.RUN:
            return run()
        if self is AnalysisGrain.ROUND:
            return round()
        if self is AnalysisGrain.AGENT:
            return agent()
        if self is AnalysisGrain.KEYED:
            return keyed()
