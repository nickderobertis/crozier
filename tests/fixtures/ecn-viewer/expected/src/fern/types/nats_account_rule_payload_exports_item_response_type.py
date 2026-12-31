

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NatsAccountRulePayloadExportsItemResponseType(enum.StrEnum):
    SINGLETON = "Singleton"
    STREAM = "Stream"
    CHUNKED = "Chunked"

    def visit(
        self,
        singleton: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
        chunked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NatsAccountRulePayloadExportsItemResponseType.SINGLETON:
            return singleton()
        if self is NatsAccountRulePayloadExportsItemResponseType.STREAM:
            return stream()
        if self is NatsAccountRulePayloadExportsItemResponseType.CHUNKED:
            return chunked()
