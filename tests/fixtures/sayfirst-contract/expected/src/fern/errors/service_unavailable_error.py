

import typing

from ..core.api_error import ApiError
from ..types.problem_document import ProblemDocument


class ServiceUnavailableError(ApiError):
    def __init__(self, body: ProblemDocument, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=503, headers=headers, body=body)
