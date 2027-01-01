

import typing

from ..core.api_error import ApiError
from ..types.discord_cron_request_failed import DiscordCronRequestFailed


class BadGatewayError(ApiError):
    def __init__(self, body: DiscordCronRequestFailed, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=502, headers=headers, body=body)
