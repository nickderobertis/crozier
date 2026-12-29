

import typing

from ..core.api_error import ApiError
from ..types.get_application_lists403response import GetApplicationLists403Response


class ForbiddenError(ApiError):
    def __init__(self, body: GetApplicationLists403Response, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=403, headers=headers, body=body)
