

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEndpointItemMode(enum.StrEnum):
    ONE_SHOT = "one_shot"
    STANDING = "standing"

    def visit(self, one_shot: typing.Callable[[], T_Result], standing: typing.Callable[[], T_Result]) -> T_Result:
        if self is WebhookEndpointItemMode.ONE_SHOT:
            return one_shot()
        if self is WebhookEndpointItemMode.STANDING:
            return standing()
