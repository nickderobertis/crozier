

import typing

from .album import Album

BundleAlbum = typing.Union[Album, typing.Optional[typing.Dict[str, typing.Any]]]
