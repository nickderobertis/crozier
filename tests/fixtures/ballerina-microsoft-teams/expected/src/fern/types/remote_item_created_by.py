

import typing

from .identity_set import IdentitySet

RemoteItemCreatedBy = typing.Union[IdentitySet, typing.Optional[typing.Dict[str, typing.Any]]]
