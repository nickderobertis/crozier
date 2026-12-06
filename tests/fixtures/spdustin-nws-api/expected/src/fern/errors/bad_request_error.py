

import typing

from ..core.api_error import ApiError
from ..types.problem_detail import ProblemDetail


class BadRequestError(ApiError):
    def __init__(self, body: ProblemDetail, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=400, headers=headers, body=body)
