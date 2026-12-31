

import typing

from ..core.api_error import ApiError
from ..types.goof import Goof


class UnprocessableEntityError(ApiError):
    def __init__(self, body: Goof, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=422, headers=headers, body=body)
