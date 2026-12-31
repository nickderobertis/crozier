

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesByTileRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesByTileRequestContext.DEFAULT:
            return default()
        if self is GetFeaturesByTileRequestContext.EXTENSION:
            return extension()
        if self is GetFeaturesByTileRequestContext.SUPER:
            return super()
