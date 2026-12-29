

import typing

from .authorization_failed import AuthorizationFailed
from .unauthorized import Unauthorized

UnauthorizedErrorBody = typing.Union[Unauthorized, AuthorizationFailed]
