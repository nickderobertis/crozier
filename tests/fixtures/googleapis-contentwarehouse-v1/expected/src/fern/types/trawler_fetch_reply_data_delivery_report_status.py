

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataDeliveryReportStatus(enum.StrEnum):
    """
    Status of the transfer action.
    """

    TRANSFER_UNSPECIFIED = "TRANSFER_UNSPECIFIED"
    TRANSFER_OK = "TRANSFER_OK"
    TRANSFER_UNAVAILABLE = "TRANSFER_UNAVAILABLE"
    TRANSFER_INTERNAL = "TRANSFER_INTERNAL"
    TRANSFER_INVALID_DESTINATION = "TRANSFER_INVALID_DESTINATION"
    TRANSFER_PERMISSION_DENIED = "TRANSFER_PERMISSION_DENIED"
    TRANSFER_RESOURCE_EXHAUSTED = "TRANSFER_RESOURCE_EXHAUSTED"
    TRANSFER_NOT_ATTEMPTED = "TRANSFER_NOT_ATTEMPTED"

    def visit(
        self,
        transfer_unspecified: typing.Callable[[], T_Result],
        transfer_ok: typing.Callable[[], T_Result],
        transfer_unavailable: typing.Callable[[], T_Result],
        transfer_internal: typing.Callable[[], T_Result],
        transfer_invalid_destination: typing.Callable[[], T_Result],
        transfer_permission_denied: typing.Callable[[], T_Result],
        transfer_resource_exhausted: typing.Callable[[], T_Result],
        transfer_not_attempted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_UNSPECIFIED:
            return transfer_unspecified()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_OK:
            return transfer_ok()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_UNAVAILABLE:
            return transfer_unavailable()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_INTERNAL:
            return transfer_internal()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_INVALID_DESTINATION:
            return transfer_invalid_destination()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_PERMISSION_DENIED:
            return transfer_permission_denied()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_RESOURCE_EXHAUSTED:
            return transfer_resource_exhausted()
        if self is TrawlerFetchReplyDataDeliveryReportStatus.TRANSFER_NOT_ATTEMPTED:
            return transfer_not_attempted()
