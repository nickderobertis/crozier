

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourceModel(enum.StrEnum):
    EXECUTION = "Execution"
    TASK_EXECUTION = "TaskExecution"
    ACTION_EXECUTION = "ActionExecution"

    def visit(
        self,
        execution: typing.Callable[[], T_Result],
        task_execution: typing.Callable[[], T_Result],
        action_execution: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SourceModel.EXECUTION:
            return execution()
        if self is SourceModel.TASK_EXECUTION:
            return task_execution()
        if self is SourceModel.ACTION_EXECUTION:
            return action_execution()
