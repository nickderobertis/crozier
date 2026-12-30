

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AzureContainerInfoDataFormat(enum.StrEnum):
    """
    Storage format used for the file represented by the share.
    """

    BLOCK_BLOB = "BlockBlob"
    PAGE_BLOB = "PageBlob"
    AZURE_FILE = "AzureFile"

    def visit(
        self,
        block_blob: typing.Callable[[], T_Result],
        page_blob: typing.Callable[[], T_Result],
        azure_file: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AzureContainerInfoDataFormat.BLOCK_BLOB:
            return block_blob()
        if self is AzureContainerInfoDataFormat.PAGE_BLOB:
            return page_blob()
        if self is AzureContainerInfoDataFormat.AZURE_FILE:
            return azure_file()
