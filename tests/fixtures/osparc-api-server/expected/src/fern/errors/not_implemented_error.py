

import typing

from ..core.api_error import ApiError
from ..types.job import Job


class NotImplementedError(ApiError):
    def __init__(self, body: Job, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=501, headers=headers, body=body)
