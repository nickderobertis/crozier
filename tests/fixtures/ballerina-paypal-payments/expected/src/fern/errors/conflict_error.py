

import typing

from ..core.api_error import ApiError
from ..types.inline_response409 import InlineResponse409


class ConflictError(ApiError):
    def __init__(self, body: InlineResponse409, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=409, headers=headers, body=body)
