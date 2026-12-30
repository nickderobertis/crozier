

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoAgentInformationExecutionPath(enum.StrEnum):
    HARPOON_DEFAULT = "HARPOON_DEFAULT"
    STUBBY = "STUBBY"

    def visit(self, harpoon_default: typing.Callable[[], T_Result], stubby: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoAgentInformationExecutionPath.HARPOON_DEFAULT:
            return harpoon_default()
        if self is AssistantVerticalsHomeautomationProtoAgentInformationExecutionPath.STUBBY:
            return stubby()
