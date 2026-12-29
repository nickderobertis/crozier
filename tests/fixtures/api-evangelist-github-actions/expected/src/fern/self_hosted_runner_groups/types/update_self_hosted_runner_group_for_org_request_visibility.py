

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateSelfHostedRunnerGroupForOrgRequestVisibility(enum.StrEnum):
    SELECTED = "selected"
    ALL = "all"
    PRIVATE = "private"

    def visit(
        self,
        selected: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED:
            return selected()
        if self is UpdateSelfHostedRunnerGroupForOrgRequestVisibility.ALL:
            return all_()
        if self is UpdateSelfHostedRunnerGroupForOrgRequestVisibility.PRIVATE:
            return private()
