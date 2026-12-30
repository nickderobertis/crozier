

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    OK = "OK"
    PARTIAL = "PARTIAL"
    LOOP = "LOOP"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ok: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        loop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus.OK:
            return ok()
        if self is AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus.PARTIAL:
            return partial()
        if self is AppsPeopleOzExternalMergedpeopleapiManagementUpchainStatus.LOOP:
            return loop()
