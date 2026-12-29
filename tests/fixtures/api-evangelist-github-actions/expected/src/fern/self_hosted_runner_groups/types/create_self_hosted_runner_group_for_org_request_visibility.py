

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateSelfHostedRunnerGroupForOrgRequestVisibility(enum.StrEnum):
    SELECTED = "selected"
    ALL = "all"
    PRIVATE = "private"

    def visit(
        self,
        selected: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED:
            return selected()
        if self is CreateSelfHostedRunnerGroupForOrgRequestVisibility.ALL:
            return all_()
        if self is CreateSelfHostedRunnerGroupForOrgRequestVisibility.PRIVATE:
            return private()
