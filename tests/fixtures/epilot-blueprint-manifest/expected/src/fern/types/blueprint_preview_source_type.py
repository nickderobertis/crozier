

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintPreviewSourceType(enum.StrEnum):
    MARKETPLACE = "marketplace"
    FILE = "file"

    def visit(self, marketplace: typing.Callable[[], T_Result], file: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintPreviewSourceType.MARKETPLACE:
            return marketplace()
        if self is BlueprintPreviewSourceType.FILE:
            return file()
