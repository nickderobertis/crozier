

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsTargetDeviceLogLowConfidenceReason(enum.StrEnum):
    UNKNOWN_REASON = "UNKNOWN_REASON"
    LOCAL_FALLBACK = "LOCAL_FALLBACK"
    MANUAL_DEFINED_REASON = "MANUAL_DEFINED_REASON"
    SINGLE_NEARBY_DEVICE = "SINGLE_NEARBY_DEVICE"
    PERSONAL_RESPONSE_BIT_OPTOUT_ON_LOCKED_PHONE = "PERSONAL_RESPONSE_BIT_OPTOUT_ON_LOCKED_PHONE"
    FURTHER_LOCAL_DEVICE = "FURTHER_LOCAL_DEVICE"
    RESULT_FROM_DEFAULT_MEDIA_OUTPUT_PROMOTER = "RESULT_FROM_DEFAULT_MEDIA_OUTPUT_PROMOTER"

    def visit(
        self,
        unknown_reason: typing.Callable[[], T_Result],
        local_fallback: typing.Callable[[], T_Result],
        manual_defined_reason: typing.Callable[[], T_Result],
        single_nearby_device: typing.Callable[[], T_Result],
        personal_response_bit_optout_on_locked_phone: typing.Callable[[], T_Result],
        further_local_device: typing.Callable[[], T_Result],
        result_from_default_media_output_promoter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.UNKNOWN_REASON:
            return unknown_reason()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.LOCAL_FALLBACK:
            return local_fallback()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.MANUAL_DEFINED_REASON:
            return manual_defined_reason()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.SINGLE_NEARBY_DEVICE:
            return single_nearby_device()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.PERSONAL_RESPONSE_BIT_OPTOUT_ON_LOCKED_PHONE:
            return personal_response_bit_optout_on_locked_phone()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.FURTHER_LOCAL_DEVICE:
            return further_local_device()
        if self is AssistantLogsTargetDeviceLogLowConfidenceReason.RESULT_FROM_DEFAULT_MEDIA_OUTPUT_PROMOTER:
            return result_from_default_media_output_promoter()
