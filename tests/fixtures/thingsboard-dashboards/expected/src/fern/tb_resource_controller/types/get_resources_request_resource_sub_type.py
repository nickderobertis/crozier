

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourcesRequestResourceSubType(enum.StrEnum):
    EXTENSION = "EXTENSION"
    MODULE = "MODULE"

    def visit(self, extension: typing.Callable[[], T_Result], module: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetResourcesRequestResourceSubType.EXTENSION:
            return extension()
        if self is GetResourcesRequestResourceSubType.MODULE:
            return module()
