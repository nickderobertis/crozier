

import typing

from ..core.api_error import ApiError
from ..types.response_error import ResponseError


class MethodNotAllowedError(ApiError):
    def __init__(self, body: ResponseError, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=405, headers=headers, body=body)
