

import typing

from .bad_request import BadRequest
from .http_api_decode_error import HttpApiDecodeError

BadRequestErrorBody = typing.Union[HttpApiDecodeError, BadRequest]
