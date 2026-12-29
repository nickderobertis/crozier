

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventProjectUpdatedType(enum.StrEnum):
    PROJECT_UPDATED = "project.updated"

    def visit(self, project_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventProjectUpdatedType.PROJECT_UPDATED:
            return project_updated()
