

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoAgentInformationAuthType(enum.StrEnum):
    OPEN_AUTH_DEFAULT = "OPEN_AUTH_DEFAULT"
    NEST_AUTH_PROXY = "NEST_AUTH_PROXY"

    def visit(
        self, open_auth_default: typing.Callable[[], T_Result], nest_auth_proxy: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoAgentInformationAuthType.OPEN_AUTH_DEFAULT:
            return open_auth_default()
        if self is AssistantVerticalsHomeautomationProtoAgentInformationAuthType.NEST_AUTH_PROXY:
            return nest_auth_proxy()
