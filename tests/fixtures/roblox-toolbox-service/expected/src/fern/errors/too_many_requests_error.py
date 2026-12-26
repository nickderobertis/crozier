

import typing

from ..core.api_error import ApiError
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody


class TooManyRequestsError(ApiError):
    def __init__(
        self, body: typing.Optional[TooManyRequestsErrorBody], headers: typing.Optional[typing.Dict[str, str]] = None
    ):
        super().__init__(status_code=429, headers=headers, body=body)
