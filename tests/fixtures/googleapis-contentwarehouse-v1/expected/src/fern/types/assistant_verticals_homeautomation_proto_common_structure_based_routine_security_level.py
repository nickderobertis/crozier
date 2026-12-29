

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel(enum.StrEnum):
    """
    The security level of the Structure Based Routine as determined by the most security-sensitive task.
    """

    UNKNOWN = "UNKNOWN"
    ALLOW_UNVERIFIED = "ALLOW_UNVERIFIED"
    ALLOW_VERIFIED = "ALLOW_VERIFIED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        allow_unverified: typing.Callable[[], T_Result],
        allow_verified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel.UNKNOWN:
            return unknown()
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel.ALLOW_UNVERIFIED:
            return allow_unverified()
        if self is AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineSecurityLevel.ALLOW_VERIFIED:
            return allow_verified()
