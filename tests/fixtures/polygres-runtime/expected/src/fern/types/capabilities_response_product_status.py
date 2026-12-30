

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CapabilitiesResponseProductStatus(enum.StrEnum):
    PREVIEW = "preview"

    def visit(self, preview: typing.Callable[[], T_Result]) -> T_Result:
        if self is CapabilitiesResponseProductStatus.PREVIEW:
            return preview()
