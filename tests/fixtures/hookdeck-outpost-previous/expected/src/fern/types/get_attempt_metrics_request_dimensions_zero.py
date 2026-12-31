

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetAttemptMetricsRequestDimensionsZero(enum.StrEnum):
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
        if self is GetAttemptMetricsRequestDimensionsZero.TENANT_ID:
            return tenant_id()
        if self is GetAttemptMetricsRequestDimensionsZero.DESTINATION_ID:
            return destination_id()
        if self is GetAttemptMetricsRequestDimensionsZero.DESTINATION_TYPE:
            return destination_type()
        if self is GetAttemptMetricsRequestDimensionsZero.TOPIC:
            return topic()
        if self is GetAttemptMetricsRequestDimensionsZero.STATUS:
            return status()
        if self is GetAttemptMetricsRequestDimensionsZero.CODE:
            return code()
        if self is GetAttemptMetricsRequestDimensionsZero.MANUAL:
            return manual()
        if self is GetAttemptMetricsRequestDimensionsZero.ATTEMPT_NUMBER:
            return attempt_number()
