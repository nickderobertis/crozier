

import typing

from .item_reference import ItemReference

RemoteItemParentReference = typing.Union[ItemReference, typing.Optional[typing.Dict[str, typing.Any]]]
