

import typing

from .file import File

RemoteItemFile = typing.Union[File, typing.Optional[typing.Dict[str, typing.Any]]]
