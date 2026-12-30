

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus(enum.StrEnum):
    VALIDATION_UNKNOWN = "VALIDATION_UNKNOWN"
    SELFLINK = "SELFLINK"
    NO_BACKLINK = "NO_BACKLINK"
    HAS_BACKLINK = "HAS_BACKLINK"
    BLINDLY_TRUSTED = "BLINDLY_TRUSTED"
    BLINDLY_TRUSTED_WITH_BACKLINK = "BLINDLY_TRUSTED_WITH_BACKLINK"

    def visit(
        self,
        validation_unknown: typing.Callable[[], T_Result],
        selflink: typing.Callable[[], T_Result],
        no_backlink: typing.Callable[[], T_Result],
        has_backlink: typing.Callable[[], T_Result],
        blindly_trusted: typing.Callable[[], T_Result],
        blindly_trusted_with_backlink: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.VALIDATION_UNKNOWN:
            return validation_unknown()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.SELFLINK:
            return selflink()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.NO_BACKLINK:
            return no_backlink()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.HAS_BACKLINK:
            return has_backlink()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.BLINDLY_TRUSTED:
            return blindly_trusted()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus.BLINDLY_TRUSTED_WITH_BACKLINK:
            return blindly_trusted_with_backlink()
