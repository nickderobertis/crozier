

import typing

from ..core.api_error import ApiError
from ..types.insufficient_credits_response import InsufficientCreditsResponse


class PaymentRequiredError(ApiError):
    def __init__(self, body: InsufficientCreditsResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=402, headers=headers, body=body)
