

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadReqBodyContentLayout(enum.StrEnum):
    ORIGINAL = "Original"
    CREATE_SUBFOLDER = "Create subfolder"
    DONT_CREATE_SUBFOLDER = "Don't create subfolder"

    def visit(
        self,
        original: typing.Callable[[], T_Result],
        create_subfolder: typing.Callable[[], T_Result],
        dont_create_subfolder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DownloadReqBodyContentLayout.ORIGINAL:
            return original()
        if self is DownloadReqBodyContentLayout.CREATE_SUBFOLDER:
            return create_subfolder()
        if self is DownloadReqBodyContentLayout.DONT_CREATE_SUBFOLDER:
            return dont_create_subfolder()
