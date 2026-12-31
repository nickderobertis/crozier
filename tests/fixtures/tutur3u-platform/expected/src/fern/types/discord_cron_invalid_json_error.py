

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscordCronInvalidJsonError(enum.StrEnum):
    INVALID_JSON_FROM_DISCORD_APP = "Invalid JSON from Discord app"

    def visit(self, invalid_json_from_discord_app: typing.Callable[[], T_Result]) -> T_Result:
        if self is DiscordCronInvalidJsonError.INVALID_JSON_FROM_DISCORD_APP:
            return invalid_json_from_discord_app()
