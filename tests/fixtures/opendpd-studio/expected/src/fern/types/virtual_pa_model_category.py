

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VirtualPaModelCategory(enum.StrEnum):
    REFERENCE = "reference"
    STATIC = "static"
    MEMORY = "memory"
    DYNAMICS = "dynamics"
    ARCHITECTURE = "architecture"

    def visit(
        self,
        reference: typing.Callable[[], T_Result],
        static: typing.Callable[[], T_Result],
        memory: typing.Callable[[], T_Result],
        dynamics: typing.Callable[[], T_Result],
        architecture: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VirtualPaModelCategory.REFERENCE:
            return reference()
        if self is VirtualPaModelCategory.STATIC:
            return static()
        if self is VirtualPaModelCategory.MEMORY:
            return memory()
        if self is VirtualPaModelCategory.DYNAMICS:
            return dynamics()
        if self is VirtualPaModelCategory.ARCHITECTURE:
            return architecture()
