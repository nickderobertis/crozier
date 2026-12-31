

import typing

from ..core.api_error import ApiError
from ..types.client_error_response import ClientErrorResponse


class BadRequestError(ApiError):
    def __init__(self, body: ClientErrorResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=400, headers=headers, body=body)
