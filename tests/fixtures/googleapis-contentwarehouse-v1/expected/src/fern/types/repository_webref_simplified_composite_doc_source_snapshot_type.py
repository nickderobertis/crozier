

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType(enum.StrEnum):
    BASE = "BASE"
    DAILY = "DAILY"
    ALEXANDRIA_BASE_SNAPSHOTS = "ALEXANDRIA_BASE_SNAPSHOTS"
    UNIFIED_ZEPPELIN = "UNIFIED_ZEPPELIN"
    UNIFIED_ZEPPELIN_HIGH_QUALITY = "UNIFIED_ZEPPELIN_HIGH_QUALITY"
    UNIFIED_ZEPPELIN_MEDIUM_QUALITY = "UNIFIED_ZEPPELIN_MEDIUM_QUALITY"
    UNIFIED_ZEPPELIN_LOW_QUALITY = "UNIFIED_ZEPPELIN_LOW_QUALITY"
    UNIFIED_LANDFILL = "UNIFIED_LANDFILL"
    UZLQ_AND_UL = "UZLQ_AND_UL"
    QUALITY_SWAP_BASE = "QUALITY_SWAP_BASE"
    QUALITY_SWAP_UNIFIED_ZEPPELIN = "QUALITY_SWAP_UNIFIED_ZEPPELIN"
    QUALITY_SWAP_UNIFIED_ZEPPELIN_HIGH_QUALITY = "QUALITY_SWAP_UNIFIED_ZEPPELIN_HIGH_QUALITY"
    QUALITY_SWAP_UNIFIED_ZEPPELIN_MEDIUM_QUALITY = "QUALITY_SWAP_UNIFIED_ZEPPELIN_MEDIUM_QUALITY"
    QUALITY_SWAP_UNIFIED_ZEPPELIN_LOW_QUALITY = "QUALITY_SWAP_UNIFIED_ZEPPELIN_LOW_QUALITY"
    ADWORDS_BASE = "ADWORDS_BASE"

    def visit(
        self,
        base: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        alexandria_base_snapshots: typing.Callable[[], T_Result],
        unified_zeppelin: typing.Callable[[], T_Result],
        unified_zeppelin_high_quality: typing.Callable[[], T_Result],
        unified_zeppelin_medium_quality: typing.Callable[[], T_Result],
        unified_zeppelin_low_quality: typing.Callable[[], T_Result],
        unified_landfill: typing.Callable[[], T_Result],
        uzlq_and_ul: typing.Callable[[], T_Result],
        quality_swap_base: typing.Callable[[], T_Result],
        quality_swap_unified_zeppelin: typing.Callable[[], T_Result],
        quality_swap_unified_zeppelin_high_quality: typing.Callable[[], T_Result],
        quality_swap_unified_zeppelin_medium_quality: typing.Callable[[], T_Result],
        quality_swap_unified_zeppelin_low_quality: typing.Callable[[], T_Result],
        adwords_base: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.BASE:
            return base()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.DAILY:
            return daily()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.ALEXANDRIA_BASE_SNAPSHOTS:
            return alexandria_base_snapshots()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UNIFIED_ZEPPELIN:
            return unified_zeppelin()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UNIFIED_ZEPPELIN_HIGH_QUALITY:
            return unified_zeppelin_high_quality()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UNIFIED_ZEPPELIN_MEDIUM_QUALITY:
            return unified_zeppelin_medium_quality()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UNIFIED_ZEPPELIN_LOW_QUALITY:
            return unified_zeppelin_low_quality()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UNIFIED_LANDFILL:
            return unified_landfill()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.UZLQ_AND_UL:
            return uzlq_and_ul()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.QUALITY_SWAP_BASE:
            return quality_swap_base()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.QUALITY_SWAP_UNIFIED_ZEPPELIN:
            return quality_swap_unified_zeppelin()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.QUALITY_SWAP_UNIFIED_ZEPPELIN_HIGH_QUALITY:
            return quality_swap_unified_zeppelin_high_quality()
        if (
            self
            is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.QUALITY_SWAP_UNIFIED_ZEPPELIN_MEDIUM_QUALITY
        ):
            return quality_swap_unified_zeppelin_medium_quality()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.QUALITY_SWAP_UNIFIED_ZEPPELIN_LOW_QUALITY:
            return quality_swap_unified_zeppelin_low_quality()
        if self is RepositoryWebrefSimplifiedCompositeDocSourceSnapshotType.ADWORDS_BASE:
            return adwords_base()
