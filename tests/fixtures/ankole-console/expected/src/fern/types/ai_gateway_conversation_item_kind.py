

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayConversationItemKind(enum.StrEnum):
    SIGNAL = "signal"
    DREAMING = "dreaming"
    JOB = "job"
    RESPONSES_API = "responses_api"
    CUSTOM = "custom"

    def visit(
        self,
        signal: typing.Callable[[], T_Result],
        dreaming: typing.Callable[[], T_Result],
        job: typing.Callable[[], T_Result],
        responses_api: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayConversationItemKind.SIGNAL:
            return signal()
        if self is AiGatewayConversationItemKind.DREAMING:
            return dreaming()
        if self is AiGatewayConversationItemKind.JOB:
            return job()
        if self is AiGatewayConversationItemKind.RESPONSES_API:
            return responses_api()
        if self is AiGatewayConversationItemKind.CUSTOM:
            return custom()
