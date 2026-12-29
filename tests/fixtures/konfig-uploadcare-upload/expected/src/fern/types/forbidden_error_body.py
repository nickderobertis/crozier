

import typing

from .public_key_invalid_error import PublicKeyInvalidError
from .public_key_required_error import PublicKeyRequiredError

ForbiddenErrorBody = typing.Union[PublicKeyRequiredError, PublicKeyInvalidError]
