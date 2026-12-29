

import typing

from ..core.api_error import ApiError
from ..types.unprocessable_content_response import UnprocessableContentResponse


class UnprocessableEntityError(ApiError):
    def __init__(self, body: UnprocessableContentResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=422, headers=headers, body=body)
