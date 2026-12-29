

import typing

from ..core.api_error import ApiError
from ..types.spring_error_response import SpringErrorResponse


class TooManyRequestsError(ApiError):
    def __init__(self, body: SpringErrorResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=429, headers=headers, body=body)
