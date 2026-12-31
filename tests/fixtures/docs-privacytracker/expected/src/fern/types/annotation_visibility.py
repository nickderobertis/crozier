

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnnotationVisibility(enum.StrEnum):
    """
    Notes flagged `private` are unconditionally excluded from audit-bundle exports.
    """

    EXPORT = "export"
    PRIVATE = "private"

    def visit(self, export: typing.Callable[[], T_Result], private: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnnotationVisibility.EXPORT:
            return export()
        if self is AnnotationVisibility.PRIVATE:
            return private()
