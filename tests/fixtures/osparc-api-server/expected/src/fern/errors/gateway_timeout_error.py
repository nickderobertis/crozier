

import typing

from ..core.api_error import ApiError
from ..types.error_get import ErrorGet


class GatewayTimeoutError(ApiError):
    def __init__(self, body: ErrorGet, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=504, headers=headers, body=body)
