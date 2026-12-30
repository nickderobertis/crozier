

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateWebhookEndpointResponseStatus(enum.StrEnum):
    ACTIVE = "active"
    DISABLED = "disabled"

    def visit(self, active: typing.Callable[[], T_Result], disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateWebhookEndpointResponseStatus.ACTIVE:
            return active()
        if self is CreateWebhookEndpointResponseStatus.DISABLED:
            return disabled()
