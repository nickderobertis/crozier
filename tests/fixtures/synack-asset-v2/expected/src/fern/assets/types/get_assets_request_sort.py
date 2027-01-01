

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetsRequestSort(enum.StrEnum):
    LOCATION = "location"
    LABEL = "label"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"
    LAST_REACHABLE_AT = "lastReachableAt"
    LAST_SCAN = "lastScan"

    def visit(
        self,
        location: typing.Callable[[], T_Result],
        label: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
        last_reachable_at: typing.Callable[[], T_Result],
        last_scan: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAssetsRequestSort.LOCATION:
            return location()
        if self is GetAssetsRequestSort.LABEL:
            return label()
        if self is GetAssetsRequestSort.CREATED_AT:
            return created_at()
        if self is GetAssetsRequestSort.UPDATED_AT:
            return updated_at()
        if self is GetAssetsRequestSort.LAST_REACHABLE_AT:
            return last_reachable_at()
        if self is GetAssetsRequestSort.LAST_SCAN:
            return last_scan()
