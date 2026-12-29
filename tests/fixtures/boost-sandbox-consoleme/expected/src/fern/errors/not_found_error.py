

import typing

from ..core.api_error import ApiError
from ..types.web_response import WebResponse


class NotFoundError(ApiError):
    def __init__(self, body: WebResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=404, headers=headers, body=body)
