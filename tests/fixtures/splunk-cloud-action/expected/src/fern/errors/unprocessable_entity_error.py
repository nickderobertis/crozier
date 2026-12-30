

import typing

from ..core.api_error import ApiError
from ..types.service_error import ServiceError


class UnprocessableEntityError(ApiError):
    def __init__(self, body: ServiceError, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=422, headers=headers, body=body)
