

import typing

from ..core.api_error import ApiError
from ..types.get_capture_sessions400response import GetCaptureSessions400Response


class BadRequestError(ApiError):
    def __init__(self, body: GetCaptureSessions400Response, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=400, headers=headers, body=body)
