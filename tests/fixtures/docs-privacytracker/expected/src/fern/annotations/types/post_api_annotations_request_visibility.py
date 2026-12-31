

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiAnnotationsRequestVisibility(enum.StrEnum):
    EXPORT = "export"
    PRIVATE = "private"

    def visit(self, export: typing.Callable[[], T_Result], private: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApiAnnotationsRequestVisibility.EXPORT:
            return export()
        if self is PostApiAnnotationsRequestVisibility.PRIVATE:
            return private()
