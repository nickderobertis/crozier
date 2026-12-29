

import typing

from ..core.api_error import ApiError
from ..types.jsonapi_error_response import JsonapiErrorResponse


class MethodNotAllowedError(ApiError):
    def __init__(self, body: JsonapiErrorResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=405, headers=headers, body=body)
