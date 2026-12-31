

import typing

from ..core.api_error import ApiError
from ..types.did_resolution_result import DidResolutionResult


class GoneError(ApiError):
    def __init__(self, body: DidResolutionResult, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=410, headers=headers, body=body)
