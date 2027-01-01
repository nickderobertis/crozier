

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteFeaturesRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeleteFeaturesRequestContext.DEFAULT:
            return default()
        if self is DeleteFeaturesRequestContext.EXTENSION:
            return extension()
        if self is DeleteFeaturesRequestContext.SUPER:
            return super()
