

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1VersionState(enum.StrEnum):
    """
    Output only. The state of a version.
    """

    UNKNOWN = "UNKNOWN"
    READY = "READY"
    CREATING = "CREATING"
    FAILED = "FAILED"
    DELETING = "DELETING"
    UPDATING = "UPDATING"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        creating: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
        updating: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1VersionState.UNKNOWN:
            return unknown()
        if self is GoogleCloudMlV1VersionState.READY:
            return ready()
        if self is GoogleCloudMlV1VersionState.CREATING:
            return creating()
        if self is GoogleCloudMlV1VersionState.FAILED:
            return failed()
        if self is GoogleCloudMlV1VersionState.DELETING:
            return deleting()
        if self is GoogleCloudMlV1VersionState.UPDATING:
            return updating()
