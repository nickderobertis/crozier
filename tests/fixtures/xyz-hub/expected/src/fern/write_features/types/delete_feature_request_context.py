

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteFeatureRequestContext(enum.StrEnum):
    DEFAULT = "default"
    EXTENSION = "extension"
    SUPER = "super"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        super: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeleteFeatureRequestContext.DEFAULT:
            return default()
        if self is DeleteFeatureRequestContext.EXTENSION:
            return extension()
        if self is DeleteFeatureRequestContext.SUPER:
            return super()
