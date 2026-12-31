

import typing

from ..core.api_error import ApiError
from ..types.base_response import BaseResponse


class ServiceUnavailableError(ApiError):
    def __init__(self, body: BaseResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=503, headers=headers, body=body)
