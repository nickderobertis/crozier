

import typing

from ..core.api_error import ApiError
from ..types.internal_server_error_body import InternalServerErrorBody


class VariantAlsoNegotiatesError(ApiError):
    def __init__(self, body: InternalServerErrorBody, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=506, headers=headers, body=body)
