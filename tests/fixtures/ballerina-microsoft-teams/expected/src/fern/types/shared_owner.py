

import typing

from .identity_set import IdentitySet

SharedOwner = typing.Union[IdentitySet, typing.Optional[typing.Dict[str, typing.Any]]]
