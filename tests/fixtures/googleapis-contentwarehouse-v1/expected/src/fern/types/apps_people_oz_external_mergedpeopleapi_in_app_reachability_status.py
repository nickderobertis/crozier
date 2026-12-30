

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus(enum.StrEnum):
    UNKNOWN_REACHABLE_STATUS = "UNKNOWN_REACHABLE_STATUS"
    REACHABLE = "REACHABLE"
    NOT_REACHABLE = "NOT_REACHABLE"

    def visit(
        self,
        unknown_reachable_status: typing.Callable[[], T_Result],
        reachable: typing.Callable[[], T_Result],
        not_reachable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus.UNKNOWN_REACHABLE_STATUS:
            return unknown_reachable_status()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus.REACHABLE:
            return reachable()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus.NOT_REACHABLE:
            return not_reachable()
