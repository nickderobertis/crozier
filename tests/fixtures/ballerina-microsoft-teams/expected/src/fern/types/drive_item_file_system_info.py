

import typing

from .file_system_info import FileSystemInfo

DriveItemFileSystemInfo = typing.Union[FileSystemInfo, typing.Optional[typing.Dict[str, typing.Any]]]
