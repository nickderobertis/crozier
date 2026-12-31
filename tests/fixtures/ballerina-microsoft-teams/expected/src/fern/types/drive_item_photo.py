

import typing

from .photo import Photo

DriveItemPhoto = typing.Union[Photo, typing.Optional[typing.Dict[str, typing.Any]]]
