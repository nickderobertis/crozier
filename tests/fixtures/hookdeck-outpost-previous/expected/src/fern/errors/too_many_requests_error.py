

import typing

from ..core.api_error import ApiError
from ..types.rate_limited import RateLimited


class TooManyRequestsError(ApiError):
    def __init__(self, body: RateLimited, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=429, headers=headers, body=body)
