

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetEventMetricsRequestDimensionsOneItem(enum.StrEnum):
    TENANT_ID = "tenant_id"
    TOPIC = "topic"
    DESTINATION_ID = "destination_id"

    def visit(
        self,
        tenant_id: typing.Callable[[], T_Result],
        topic: typing.Callable[[], T_Result],
        destination_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetEventMetricsRequestDimensionsOneItem.TENANT_ID:
            return tenant_id()
        if self is GetEventMetricsRequestDimensionsOneItem.TOPIC:
            return topic()
        if self is GetEventMetricsRequestDimensionsOneItem.DESTINATION_ID:
            return destination_id()
