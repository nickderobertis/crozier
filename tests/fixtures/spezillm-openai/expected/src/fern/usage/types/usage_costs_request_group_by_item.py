

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageCostsRequestGroupByItem(enum.StrEnum):
    PROJECT_ID = "project_id"
    LINE_ITEM = "line_item"

    def visit(self, project_id: typing.Callable[[], T_Result], line_item: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageCostsRequestGroupByItem.PROJECT_ID:
            return project_id()
        if self is UsageCostsRequestGroupByItem.LINE_ITEM:
            return line_item()
