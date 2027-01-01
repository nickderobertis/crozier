

import typing

from .remote_item import RemoteItem

DriveItemRemoteItem = typing.Union[RemoteItem, typing.Optional[typing.Dict[str, typing.Any]]]
