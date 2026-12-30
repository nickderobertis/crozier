

import typing

from ..core.api_error import ApiError
from ..types.problem_details_response import ProblemDetailsResponse


class NotFoundError(ApiError):
    def __init__(self, body: ProblemDetailsResponse, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=404, headers=headers, body=body)
