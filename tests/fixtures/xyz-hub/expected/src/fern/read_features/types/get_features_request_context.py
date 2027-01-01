

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetFeaturesRequestContext.DEFAULT:
            return default()
        if self is GetFeaturesRequestContext.EXTENSION:
            return extension()
        if self is GetFeaturesRequestContext.SUPER:
            return super()
