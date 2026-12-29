

import typing

from ..core.api_error import ApiError
from ..types.cancel_task_conflict_response import CancelTaskConflictResponse


class ConflictError(ApiError):
    def __init__(self, body: CancelTaskConflictResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=409, headers=headers, body=body)
