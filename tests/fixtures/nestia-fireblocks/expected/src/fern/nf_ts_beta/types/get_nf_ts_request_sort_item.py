

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetNfTsRequestSortItem(enum.StrEnum):
    COLLECTION_NAME = "collection.name"
    NAME = "name"
    BLOCKCHAIN_DESCRIPTOR = "blockchainDescriptor"

    def visit(
        self,
        collection_name: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        blockchain_descriptor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetNfTsRequestSortItem.COLLECTION_NAME:
            return collection_name()
        if self is GetNfTsRequestSortItem.NAME:
            return name()
        if self is GetNfTsRequestSortItem.BLOCKCHAIN_DESCRIPTOR:
            return blockchain_descriptor()
