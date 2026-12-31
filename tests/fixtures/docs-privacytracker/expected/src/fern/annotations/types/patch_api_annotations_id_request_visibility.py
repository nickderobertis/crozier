

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchApiAnnotationsIdRequestVisibility(enum.StrEnum):
    EXPORT = "export"
    PRIVATE = "private"

    def visit(self, export: typing.Callable[[], T_Result], private: typing.Callable[[], T_Result]) -> T_Result:
        if self is PatchApiAnnotationsIdRequestVisibility.EXPORT:
            return export()
        if self is PatchApiAnnotationsIdRequestVisibility.PRIVATE:
            return private()
