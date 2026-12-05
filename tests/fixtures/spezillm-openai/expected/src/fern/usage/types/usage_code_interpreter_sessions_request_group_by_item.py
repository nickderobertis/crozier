

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageCodeInterpreterSessionsRequestGroupByItem(enum.StrEnum):
    PROJECT_ID = "project_id"

    def visit(self, project_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageCodeInterpreterSessionsRequestGroupByItem.PROJECT_ID:
            return project_id()
