

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApplicationsRequestSortBy(enum.StrEnum):
    NAME = "name"
    THROTTLING_POLICY = "throttlingPolicy"
    STATUS = "status"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        throttling_policy: typing.Callable[[], T_Result],
        status: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApplicationsRequestSortBy.NAME:
            return name()
        if self is GetApplicationsRequestSortBy.THROTTLING_POLICY:
            return throttling_policy()
        if self is GetApplicationsRequestSortBy.STATUS:
            return status()
