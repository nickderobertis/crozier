

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetAttemptMetricsRequestDimensionsOneItem(enum.StrEnum):
    TENANT_ID = "tenant_id"
    DESTINATION_ID = "destination_id"
    DESTINATION_TYPE = "destination_type"
    TOPIC = "topic"
    STATUS = "status"
    CODE = "code"
    MANUAL = "manual"
    ATTEMPT_NUMBER = "attempt_number"

    def visit(
        self,
        tenant_id: typing.Callable[[], T_Result],
        destination_id: typing.Callable[[], T_Result],
        destination_type: typing.Callable[[], T_Result],
        topic: typing.Callable[[], T_Result],
        status: typing.Callable[[], T_Result],
        code: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        attempt_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAttemptMetricsRequestDimensionsOneItem.TENANT_ID:
            return tenant_id()
        if self is GetAttemptMetricsRequestDimensionsOneItem.DESTINATION_ID:
            return destination_id()
        if self is GetAttemptMetricsRequestDimensionsOneItem.DESTINATION_TYPE:
            return destination_type()
        if self is GetAttemptMetricsRequestDimensionsOneItem.TOPIC:
            return topic()
        if self is GetAttemptMetricsRequestDimensionsOneItem.STATUS:
            return status()
        if self is GetAttemptMetricsRequestDimensionsOneItem.CODE:
            return code()
        if self is GetAttemptMetricsRequestDimensionsOneItem.MANUAL:
            return manual()
        if self is GetAttemptMetricsRequestDimensionsOneItem.ATTEMPT_NUMBER:
            return attempt_number()
