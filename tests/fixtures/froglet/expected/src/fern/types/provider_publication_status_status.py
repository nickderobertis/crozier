

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderPublicationStatusStatus(enum.StrEnum):
    """
    `active` exposes `selected_revision_hash`; `paused` and `unpublished` retain the selected rollback target but remove the offer from the active projection.
    """

    ACTIVE = "active"
    PAUSED = "paused"
    UNPUBLISHED = "unpublished"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        unpublished: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderPublicationStatusStatus.ACTIVE:
            return active()
        if self is ProviderPublicationStatusStatus.PAUSED:
            return paused()
        if self is ProviderPublicationStatusStatus.UNPUBLISHED:
            return unpublished()
