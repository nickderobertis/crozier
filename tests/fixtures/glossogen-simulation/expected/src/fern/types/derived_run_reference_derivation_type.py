

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DerivedRunReferenceDerivationType(enum.StrEnum):
    REPLACE_AGENT = "replace_agent"
    FORK_AT_ROUND = "fork_at_round"
    CROSS_RUN_REPLACE_AGENT = "cross_run_replace_agent"

    def visit(
        self,
        replace_agent: typing.Callable[[], T_Result],
        fork_at_round: typing.Callable[[], T_Result],
        cross_run_replace_agent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DerivedRunReferenceDerivationType.REPLACE_AGENT:
            return replace_agent()
        if self is DerivedRunReferenceDerivationType.FORK_AT_ROUND:
            return fork_at_round()
        if self is DerivedRunReferenceDerivationType.CROSS_RUN_REPLACE_AGENT:
            return cross_run_replace_agent()
