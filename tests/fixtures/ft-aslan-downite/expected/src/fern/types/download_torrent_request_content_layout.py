

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadTorrentRequestContentLayout(enum.StrEnum):
    ORIGINAL = "Original"
    CREATE_SUBFOLDER = "Create subfolder"
    DONT_CREATE_SUBFOLDER = "Don't create subfolder"

    def visit(
        self,
        original: typing.Callable[[], T_Result],
        create_subfolder: typing.Callable[[], T_Result],
        dont_create_subfolder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DownloadTorrentRequestContentLayout.ORIGINAL:
            return original()
        if self is DownloadTorrentRequestContentLayout.CREATE_SUBFOLDER:
            return create_subfolder()
        if self is DownloadTorrentRequestContentLayout.DONT_CREATE_SUBFOLDER:
            return dont_create_subfolder()
