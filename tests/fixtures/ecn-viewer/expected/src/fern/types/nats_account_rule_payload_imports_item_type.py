

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NatsAccountRulePayloadImportsItemType(enum.StrEnum):
    STREAM = "stream"
    SERVICE = "service"

    def visit(self, stream: typing.Callable[[], T_Result], service: typing.Callable[[], T_Result]) -> T_Result:
        if self is NatsAccountRulePayloadImportsItemType.STREAM:
            return stream()
        if self is NatsAccountRulePayloadImportsItemType.SERVICE:
            return service()
