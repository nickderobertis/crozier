

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderListResponseAllItemModelsValueStatus(enum.StrEnum):
    ACTIVE = "active"
    DEPRECATED = "deprecated"

    def visit(self, active: typing.Callable[[], T_Result], deprecated: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderListResponseAllItemModelsValueStatus.ACTIVE:
            return active()
        if self is ProviderListResponseAllItemModelsValueStatus.DEPRECATED:
            return deprecated()
