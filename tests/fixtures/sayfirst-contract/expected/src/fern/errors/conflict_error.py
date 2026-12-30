

import typing

from ..core.api_error import ApiError
from ..types.problem_document import ProblemDocument


class ConflictError(ApiError):
    def __init__(self, body: ProblemDocument, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=409, headers=headers, body=body)
