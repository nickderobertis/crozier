

import typing

from ..core.api_error import ApiError
from ..types.http_generic_error import HttpGenericError


class ConflictError(ApiError):
    def __init__(self, body: HttpGenericError, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=409, headers=headers, body=body)
