

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingAudioUploadType(enum.StrEnum):
    """
    Method of Transmitting Audio Files for Lip-Sync. Required when mode is audio2video.
    """

    FILE = "file"
    URL = "url"

    def visit(self, file: typing.Callable[[], T_Result], url: typing.Callable[[], T_Result]) -> T_Result:
        if self is KlingAudioUploadType.FILE:
            return file()
        if self is KlingAudioUploadType.URL:
            return url()
