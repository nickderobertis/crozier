

import typing

from .pending_operations import PendingOperations

DriveItemPendingOperations = typing.Union[PendingOperations, typing.Optional[typing.Dict[str, typing.Any]]]
