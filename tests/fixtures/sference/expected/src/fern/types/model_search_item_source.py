

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelSearchItemSource(enum.StrEnum):
    CATALOG = "catalog"
    HUGGINGFACE = "huggingface"

    def visit(self, catalog: typing.Callable[[], T_Result], huggingface: typing.Callable[[], T_Result]) -> T_Result:
        if self is ModelSearchItemSource.CATALOG:
            return catalog()
        if self is ModelSearchItemSource.HUGGINGFACE:
            return huggingface()
