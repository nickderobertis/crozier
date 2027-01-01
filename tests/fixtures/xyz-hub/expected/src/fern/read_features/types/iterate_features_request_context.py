

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class IterateFeaturesRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IterateFeaturesRequestContext.DEFAULT:
            return default()
        if self is IterateFeaturesRequestContext.EXTENSION:
            return extension()
        if self is IterateFeaturesRequestContext.SUPER:
            return super()
