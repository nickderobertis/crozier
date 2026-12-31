

import typing

from .item_reference import ItemReference

BaseItemParentReference = typing.Union[ItemReference, typing.Optional[typing.Dict[str, typing.Any]]]
