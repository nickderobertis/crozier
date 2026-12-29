

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MonitoringAuthResponse(enum.StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    FAILURE = "failure"

    def visit(
        self,
        allow: typing.Callable[[], T_Result],
        deny: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MonitoringAuthResponse.ALLOW:
            return allow()
        if self is MonitoringAuthResponse.DENY:
            return deny()
        if self is MonitoringAuthResponse.FAILURE:
            return failure()
