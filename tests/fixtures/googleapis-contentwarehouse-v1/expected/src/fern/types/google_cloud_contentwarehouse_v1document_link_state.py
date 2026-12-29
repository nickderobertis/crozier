

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1DocumentLinkState(enum.StrEnum):
    """
    The state of the documentlink. If target node has been deleted, the link is marked as invalid. Removing a source node will result in removal of all associated links.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    ACTIVE = "ACTIVE"
    SOFT_DELETED = "SOFT_DELETED"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        soft_deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1DocumentLinkState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudContentwarehouseV1DocumentLinkState.ACTIVE:
            return active()
        if self is GoogleCloudContentwarehouseV1DocumentLinkState.SOFT_DELETED:
            return soft_deleted()
