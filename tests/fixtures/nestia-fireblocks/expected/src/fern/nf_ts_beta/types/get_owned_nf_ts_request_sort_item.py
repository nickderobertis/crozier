

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetOwnedNfTsRequestSortItem(enum.StrEnum):
    OWNERSHIP_LAST_UPDATE_TIME = "ownershipLastUpdateTime"
    NAME = "name"
    COLLECTION_NAME = "collection.name"
    BLOCKCHAIN_DESCRIPTOR = "blockchainDescriptor"

    def visit(
        self,
        ownership_last_update_time: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        collection_name: typing.Callable[[], T_Result],
        blockchain_descriptor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetOwnedNfTsRequestSortItem.OWNERSHIP_LAST_UPDATE_TIME:
            return ownership_last_update_time()
        if self is GetOwnedNfTsRequestSortItem.NAME:
            return name()
        if self is GetOwnedNfTsRequestSortItem.COLLECTION_NAME:
            return collection_name()
        if self is GetOwnedNfTsRequestSortItem.BLOCKCHAIN_DESCRIPTOR:
            return blockchain_descriptor()
