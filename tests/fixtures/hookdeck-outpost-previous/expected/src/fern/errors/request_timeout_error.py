

import typing

from ..core.api_error import ApiError
from ..types.timeout import Timeout


class RequestTimeoutError(ApiError):
    def __init__(self, body: Timeout, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=408, headers=headers, body=body)
