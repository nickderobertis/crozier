

import typing

from .public_error import PublicError

ActionResultPartError = typing.Union[PublicError, typing.Optional[typing.Dict[str, typing.Any]]]
