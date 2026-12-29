

import typing

from ..core.api_error import ApiError
from ..types.get_application_lists401response import GetApplicationLists401Response


class UnauthorizedError(ApiError):
    def __init__(self, body: GetApplicationLists401Response, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=401, headers=headers, body=body)
