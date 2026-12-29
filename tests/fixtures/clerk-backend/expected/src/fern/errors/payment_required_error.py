

import typing

from ..core.api_error import ApiError
from ..types.clerk_errors import ClerkErrors


class PaymentRequiredError(ApiError):
    def __init__(self, body: ClerkErrors, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=402, headers=headers, body=body)
