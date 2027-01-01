

import typing

from ..core.api_error import ApiError
from ..types.local_test_exception import LocalTestException


class MisdirectedRequestError(ApiError):
    def __init__(self, body: LocalTestException, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=421, headers=headers, body=body)
