

import typing

from .public_inner_error import PublicInnerError

PublicErrorInnerError = typing.Union[PublicInnerError, typing.Optional[typing.Dict[str, typing.Any]]]
