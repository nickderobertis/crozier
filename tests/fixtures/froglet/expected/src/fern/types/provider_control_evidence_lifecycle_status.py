

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderControlEvidenceLifecycleStatus(enum.StrEnum):
    """
    Local immutable-revision lifecycle state after publication. `legacy_unverified` is returned only for compatibility offers that have no lifecycle-eligible verified revision.
    """

    ACTIVE = "active"
    PAUSED = "paused"
    LEGACY_UNVERIFIED = "legacy_unverified"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        legacy_unverified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderControlEvidenceLifecycleStatus.ACTIVE:
            return active()
        if self is ProviderControlEvidenceLifecycleStatus.PAUSED:
            return paused()
        if self is ProviderControlEvidenceLifecycleStatus.LEGACY_UNVERIFIED:
            return legacy_unverified()
