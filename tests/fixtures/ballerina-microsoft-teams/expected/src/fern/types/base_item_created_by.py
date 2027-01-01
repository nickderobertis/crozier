

import typing

from .identity_set import IdentitySet

BaseItemCreatedBy = typing.Union[IdentitySet, typing.Optional[typing.Dict[str, typing.Any]]]
