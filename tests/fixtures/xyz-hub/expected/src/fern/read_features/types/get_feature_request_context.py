

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeatureRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeatureRequestContext.DEFAULT:
            return default()
        if self is GetFeatureRequestContext.EXTENSION:
            return extension()
        if self is GetFeatureRequestContext.SUPER:
            return super()
