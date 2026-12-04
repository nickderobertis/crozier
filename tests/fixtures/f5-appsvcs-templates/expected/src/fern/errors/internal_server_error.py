

import typing

from ..core.api_error import ApiError
from ..types.fast_response500 import FastResponse500


class InternalServerError(ApiError):
    def __init__(self, body: FastResponse500, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=500, headers=headers, body=body)
