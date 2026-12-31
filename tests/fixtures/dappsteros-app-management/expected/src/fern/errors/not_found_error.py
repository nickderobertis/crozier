

import typing

from ..core.api_error import ApiError
from ..types.base_response import BaseResponse


class NotFoundError(ApiError):
    def __init__(self, body: BaseResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=404, headers=headers, body=body)
