

import typing

from .package import Package

RemoteItemPackage = typing.Union[Package, typing.Optional[typing.Dict[str, typing.Any]]]
