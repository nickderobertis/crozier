

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDiscoveredAssetSummariesRequestSort(enum.StrEnum):
    LOCATION = "location"
    LABEL = "label"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"
    LAST_REACHABLE_AT = "lastReachableAt"

    def visit(
        self,
        location: typing.Callable[[], T_Result],
        label: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
        last_reachable_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetDiscoveredAssetSummariesRequestSort.LOCATION:
            return location()
        if self is GetDiscoveredAssetSummariesRequestSort.LABEL:
            return label()
        if self is GetDiscoveredAssetSummariesRequestSort.CREATED_AT:
            return created_at()
        if self is GetDiscoveredAssetSummariesRequestSort.UPDATED_AT:
            return updated_at()
        if self is GetDiscoveredAssetSummariesRequestSort.LAST_REACHABLE_AT:
            return last_reachable_at()
