

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesBySpatialRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesBySpatialRequestContext.DEFAULT:
            return default()
        if self is GetFeaturesBySpatialRequestContext.EXTENSION:
            return extension()
        if self is GetFeaturesBySpatialRequestContext.SUPER:
            return super()
