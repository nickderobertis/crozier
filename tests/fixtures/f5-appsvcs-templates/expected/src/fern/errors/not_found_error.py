

import typing

from ..core.api_error import ApiError
from ..types.fast_response404 import FastResponse404


class NotFoundError(ApiError):
    def __init__(self, body: FastResponse404, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=404, headers=headers, body=body)
