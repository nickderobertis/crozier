

import typing

from ..core.api_error import ApiError
from ..types.forbidden_error_body import ForbiddenErrorBody


class ForbiddenError(ApiError):
    def __init__(
        self, body: typing.Optional[ForbiddenErrorBody], headers: typing.Optional[typing.Dict[str, str]] = None
    ):
        super().__init__(status_code=403, headers=headers, body=body)
