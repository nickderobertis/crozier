

import typing

from ..core.api_error import ApiError
from ..types.client_error_response import ClientErrorResponse


class UnauthorizedError(ApiError):
    def __init__(self, body: ClientErrorResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=401, headers=headers, body=body)
