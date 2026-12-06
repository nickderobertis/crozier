

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectRateLimitObject(enum.StrEnum):
    """
    The object type, which is always `project.rate_limit`
    """

    PROJECT_RATE_LIMIT = "project.rate_limit"

    def visit(self, project_rate_limit: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectRateLimitObject.PROJECT_RATE_LIMIT:
            return project_rate_limit()
