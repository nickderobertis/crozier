

import typing

from .pending_content_update import PendingContentUpdate

PendingOperationsPendingContentUpdate = typing.Union[
    PendingContentUpdate, typing.Optional[typing.Dict[str, typing.Any]]
]
