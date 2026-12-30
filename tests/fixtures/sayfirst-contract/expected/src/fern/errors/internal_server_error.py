

import typing

from ..core.api_error import ApiError
from ..types.problem_document import ProblemDocument


class InternalServerError(ApiError):
    def __init__(self, body: ProblemDocument, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=500, headers=headers, body=body)
