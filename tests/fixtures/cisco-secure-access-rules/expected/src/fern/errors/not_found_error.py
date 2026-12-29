

import typing

from ..core.api_error import ApiError
from ..types.get_application_lists404response import GetApplicationLists404Response


class NotFoundError(ApiError):
    def __init__(self, body: GetApplicationLists404Response, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=404, headers=headers, body=body)
