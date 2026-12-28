

import typing

from ..core.api_error import ApiError
from ..types.error_message_dto import ErrorMessageDto


class BadRequestError(ApiError):
    def __init__(self, body: ErrorMessageDto, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=400, headers=headers, body=body)
