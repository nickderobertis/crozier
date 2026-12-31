

import typing

from ..core.api_error import ApiError
from ..types.bad_request import BadRequest


class ContentTooLargeError(ApiError):
    def __init__(self, body: BadRequest, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=413, headers=headers, body=body)
