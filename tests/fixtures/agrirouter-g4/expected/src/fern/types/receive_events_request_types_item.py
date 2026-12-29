

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReceiveEventsRequestTypesItem(enum.StrEnum):
    MESSAGE_RECEIVED = "MESSAGE_RECEIVED"
    FILE_RECEIVED = "FILE_RECEIVED"
    ENDPOINT_DELETED = "ENDPOINT_DELETED"
    ENDPOINTS_LIST_CHANGED = "ENDPOINTS_LIST_CHANGED"
    AUTHORIZATION_ADDED = "AUTHORIZATION_ADDED"
    AUTHORIZATION_REVOKED = "AUTHORIZATION_REVOKED"

    def visit(
        self,
        message_received: typing.Callable[[], T_Result],
        file_received: typing.Callable[[], T_Result],
        endpoint_deleted: typing.Callable[[], T_Result],
        endpoints_list_changed: typing.Callable[[], T_Result],
        authorization_added: typing.Callable[[], T_Result],
        authorization_revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReceiveEventsRequestTypesItem.MESSAGE_RECEIVED:
            return message_received()
        if self is ReceiveEventsRequestTypesItem.FILE_RECEIVED:
            return file_received()
        if self is ReceiveEventsRequestTypesItem.ENDPOINT_DELETED:
            return endpoint_deleted()
        if self is ReceiveEventsRequestTypesItem.ENDPOINTS_LIST_CHANGED:
            return endpoints_list_changed()
        if self is ReceiveEventsRequestTypesItem.AUTHORIZATION_ADDED:
            return authorization_added()
        if self is ReceiveEventsRequestTypesItem.AUTHORIZATION_REVOKED:
            return authorization_revoked()
