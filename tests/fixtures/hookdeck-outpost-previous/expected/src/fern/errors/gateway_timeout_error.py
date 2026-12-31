

import typing

from ..core.api_error import ApiError
from ..types.timeout import Timeout


class GatewayTimeoutError(ApiError):
    def __init__(self, body: Timeout, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=504, headers=headers, body=body)
