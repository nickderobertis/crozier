

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadArtifactRequestArchiveFormat(enum.StrEnum):
    ZIP = "zip"

    def visit(self, zip: typing.Callable[[], T_Result]) -> T_Result:
        if self is DownloadArtifactRequestArchiveFormat.ZIP:
            return zip()
