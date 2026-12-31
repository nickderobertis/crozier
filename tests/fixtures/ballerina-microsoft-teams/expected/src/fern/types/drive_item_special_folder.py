

import typing

from .special_folder import SpecialFolder

DriveItemSpecialFolder = typing.Union[SpecialFolder, typing.Optional[typing.Dict[str, typing.Any]]]
