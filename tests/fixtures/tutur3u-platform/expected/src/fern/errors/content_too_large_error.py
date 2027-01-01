

import typing

from ..core.api_error import ApiError
from ..types.request_body_too_large_error import RequestBodyTooLargeError


class ContentTooLargeError(ApiError):
    def __init__(self, body: RequestBodyTooLargeError, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=413, headers=headers, body=body)
