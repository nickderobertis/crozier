

import typing

from .file import File

DriveItemFile = typing.Union[File, typing.Optional[typing.Dict[str, typing.Any]]]
