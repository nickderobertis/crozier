

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1FileTypeFilterFileType(enum.StrEnum):
    """
    The type of files to return.
    """

    FILE_TYPE_UNSPECIFIED = "FILE_TYPE_UNSPECIFIED"
    ALL = "ALL"
    FOLDER = "FOLDER"
    DOCUMENT = "DOCUMENT"
    ROOT_FOLDER = "ROOT_FOLDER"

    def visit(
        self,
        file_type_unspecified: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        folder: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
        root_folder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1FileTypeFilterFileType.FILE_TYPE_UNSPECIFIED:
            return file_type_unspecified()
        if self is GoogleCloudContentwarehouseV1FileTypeFilterFileType.ALL:
            return all_()
        if self is GoogleCloudContentwarehouseV1FileTypeFilterFileType.FOLDER:
            return folder()
        if self is GoogleCloudContentwarehouseV1FileTypeFilterFileType.DOCUMENT:
            return document()
        if self is GoogleCloudContentwarehouseV1FileTypeFilterFileType.ROOT_FOLDER:
            return root_folder()
