

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyAuthPluginConfigurationParamLocationsItem(enum.StrEnum):
    HEADER = "header"
    QUERY = "query"

    def visit(self, header: typing.Callable[[], T_Result], query: typing.Callable[[], T_Result]) -> T_Result:
        if self is KeyAuthPluginConfigurationParamLocationsItem.HEADER:
            return header()
        if self is KeyAuthPluginConfigurationParamLocationsItem.QUERY:
            return query()
