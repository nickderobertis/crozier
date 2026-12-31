

import typing

from ..core.api_error import ApiError
from ..types.response_item import ResponseItem


class ServiceUnavailableError(ApiError):
    def __init__(self, body: ResponseItem, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=503, headers=headers, body=body)
