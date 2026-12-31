

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTopicAction(enum.StrEnum):
    """
    Indicates the kind of event that was executed. In most cases it's a verb. I.e. 'connected', 'created' etc...
    """

    CREATED = "created"
    UPDATED = "updated"
    DELETED = "deleted"
    DISAPPEARED = "disappeared"
    CONNECTION_RSSI_CHANGED = "connection-rssi-changed"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        updated: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        disappeared: typing.Callable[[], T_Result],
        connection_rssi_changed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventTopicAction.CREATED:
            return created()
        if self is EventTopicAction.UPDATED:
            return updated()
        if self is EventTopicAction.DELETED:
            return deleted()
        if self is EventTopicAction.DISAPPEARED:
            return disappeared()
        if self is EventTopicAction.CONNECTION_RSSI_CHANGED:
            return connection_rssi_changed()
