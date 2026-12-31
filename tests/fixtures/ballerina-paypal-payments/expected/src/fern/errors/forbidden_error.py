

import typing

from ..core.api_error import ApiError
from ..types.inline_response403 import InlineResponse403


class ForbiddenError(ApiError):
    def __init__(self, body: InlineResponse403, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=403, headers=headers, body=body)
