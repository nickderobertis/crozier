

import typing

from .body_type import BodyType

ItemBodyContentType = typing.Union[BodyType, typing.Optional[typing.Dict[str, typing.Any]]]
