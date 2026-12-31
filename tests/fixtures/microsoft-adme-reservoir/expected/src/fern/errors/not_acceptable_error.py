

import typing

from ..core.api_error import ApiError
from ..types.not_acceptable_error_body import NotAcceptableErrorBody


class NotAcceptableError(ApiError):
    def __init__(self, body: NotAcceptableErrorBody, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=406, headers=headers, body=body)
