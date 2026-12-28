

import typing

from ..core.api_error import ApiError
from ..types.authentication_service_exception_dto import AuthenticationServiceExceptionDto


class ForbiddenError(ApiError):
    def __init__(self, body: AuthenticationServiceExceptionDto, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=403, headers=headers, body=body)
