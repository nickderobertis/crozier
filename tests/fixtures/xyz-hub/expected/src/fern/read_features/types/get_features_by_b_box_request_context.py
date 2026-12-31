

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByBBoxRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesByBBoxRequestContext.DEFAULT:
            return default()
        if self is GetFeaturesByBBoxRequestContext.EXTENSION:
            return extension()
        if self is GetFeaturesByBBoxRequestContext.SUPER:
            return super()
