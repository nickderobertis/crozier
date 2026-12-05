

import typing

from ..core.api_error import ApiError
from ..types.fast_response422 import FastResponse422


class UnprocessableEntityError(ApiError):
    def __init__(self, body: FastResponse422, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=422, headers=headers, body=body)
