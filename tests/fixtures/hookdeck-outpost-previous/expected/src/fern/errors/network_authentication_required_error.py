

import typing

from ..core.api_error import ApiError
from ..types.unauthorized import Unauthorized


class NetworkAuthenticationRequiredError(ApiError):
    def __init__(self, body: Unauthorized, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=511, headers=headers, body=body)
