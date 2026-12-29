

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoRoleInformationRoleType(enum.StrEnum):
    UNDEFINED = "UNDEFINED"
    ASSISTANT_ONLY = "ASSISTANT_ONLY"
    CAST_LEGACY_LINKED = "CAST_LEGACY_LINKED"
    MANAGER = "MANAGER"

    def visit(
        self,
        undefined: typing.Callable[[], T_Result],
        assistant_only: typing.Callable[[], T_Result],
        cast_legacy_linked: typing.Callable[[], T_Result],
        manager: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoRoleInformationRoleType.UNDEFINED:
            return undefined()
        if self is AssistantVerticalsHomeautomationProtoRoleInformationRoleType.ASSISTANT_ONLY:
            return assistant_only()
        if self is AssistantVerticalsHomeautomationProtoRoleInformationRoleType.CAST_LEGACY_LINKED:
            return cast_legacy_linked()
        if self is AssistantVerticalsHomeautomationProtoRoleInformationRoleType.MANAGER:
            return manager()
