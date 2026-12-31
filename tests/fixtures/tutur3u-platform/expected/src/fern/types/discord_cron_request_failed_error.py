

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscordCronRequestFailedError(enum.StrEnum):
    DISCORD_APP_REQUEST_FAILED = "Discord app request failed"

    def visit(self, discord_app_request_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DiscordCronRequestFailedError.DISCORD_APP_REQUEST_FAILED:
            return discord_app_request_failed()
