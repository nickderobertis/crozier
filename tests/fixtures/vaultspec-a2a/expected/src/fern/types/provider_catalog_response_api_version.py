

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderCatalogResponseApiVersion(enum.StrEnum):
    V1 = "v1"

    def visit(self, v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderCatalogResponseApiVersion.V1:
            return v1()
