

import typing

from ..core.api_error import ApiError
from ..types.api_error_response import ApiErrorResponse


class ContentTooLargeError(ApiError):
    def __init__(self, body: ApiErrorResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=413, headers=headers, body=body)
