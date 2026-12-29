

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageFolder(enum.StrEnum):
    """
    Storage folder
    """

    ENCODED_VIDEO = "encoded-video"
    LIBRARY = "library"
    UPLOAD = "upload"
    PROFILE = "profile"
    THUMBS = "thumbs"
    BACKUPS = "backups"

    def visit(
        self,
        encoded_video: typing.Callable[[], T_Result],
        library: typing.Callable[[], T_Result],
        upload: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        thumbs: typing.Callable[[], T_Result],
        backups: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StorageFolder.ENCODED_VIDEO:
            return encoded_video()
        if self is StorageFolder.LIBRARY:
            return library()
        if self is StorageFolder.UPLOAD:
            return upload()
        if self is StorageFolder.PROFILE:
            return profile()
        if self is StorageFolder.THUMBS:
            return thumbs()
        if self is StorageFolder.BACKUPS:
            return backups()
