

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchIndexingDatasourcesItemsDeleteRequestMode(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    SYNCHRONOUS = "SYNCHRONOUS"
    ASYNCHRONOUS = "ASYNCHRONOUS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        synchronous: typing.Callable[[], T_Result],
        asynchronous: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchIndexingDatasourcesItemsDeleteRequestMode.UNSPECIFIED:
            return unspecified()
        if self is CloudsearchIndexingDatasourcesItemsDeleteRequestMode.SYNCHRONOUS:
            return synchronous()
        if self is CloudsearchIndexingDatasourcesItemsDeleteRequestMode.ASYNCHRONOUS:
            return asynchronous()
