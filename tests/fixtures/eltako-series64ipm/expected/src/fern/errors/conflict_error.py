

import typing

from ..core.api_error import ApiError
from ..types.response_item import ResponseItem


class ConflictError(ApiError):
    def __init__(self, body: ResponseItem, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=409, headers=headers, body=body)
