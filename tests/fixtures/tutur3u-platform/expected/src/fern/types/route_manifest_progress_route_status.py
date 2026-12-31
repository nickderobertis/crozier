

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteManifestProgressRouteStatus(enum.StrEnum):
    LEGACY_NEXT = "legacy-next"
    MIGRATED = "migrated"
    ACCEPTED_REMOVAL = "accepted-removal"

    def visit(
        self,
        legacy_next: typing.Callable[[], T_Result],
        migrated: typing.Callable[[], T_Result],
        accepted_removal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RouteManifestProgressRouteStatus.LEGACY_NEXT:
            return legacy_next()
        if self is RouteManifestProgressRouteStatus.MIGRATED:
            return migrated()
        if self is RouteManifestProgressRouteStatus.ACCEPTED_REMOVAL:
            return accepted_removal()
