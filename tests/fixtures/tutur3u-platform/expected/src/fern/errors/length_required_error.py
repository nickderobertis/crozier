

import typing

from ..core.api_error import ApiError
from ..types.request_body_length_required_error import RequestBodyLengthRequiredError


class LengthRequiredError(ApiError):
    def __init__(self, body: RequestBodyLengthRequiredError, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=411, headers=headers, body=body)
