

import typing

from ..core.api_error import ApiError


class GoneError(ApiError):
    def __init__(self, body: typing.Dict[str, typing.Any], headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=410, headers=headers, body=body)
