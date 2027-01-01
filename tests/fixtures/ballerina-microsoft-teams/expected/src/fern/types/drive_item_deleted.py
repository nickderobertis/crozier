

import typing

from .deleted import Deleted

DriveItemDeleted = typing.Union[Deleted, typing.Optional[typing.Dict[str, typing.Any]]]
