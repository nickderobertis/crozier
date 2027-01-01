

import typing

from ..core.api_error import ApiError
from ..types.global_test_exception import GlobalTestException


class InternalServerError(ApiError):
    def __init__(self, body: GlobalTestException, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=500, headers=headers, body=body)
