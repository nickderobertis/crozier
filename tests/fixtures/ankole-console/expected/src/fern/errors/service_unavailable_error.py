

import typing

from ..core.api_error import ApiError
from ..types.console_api_error_envelope import ConsoleApiErrorEnvelope


class ServiceUnavailableError(ApiError):
    def __init__(self, body: ConsoleApiErrorEnvelope, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=503, headers=headers, body=body)
