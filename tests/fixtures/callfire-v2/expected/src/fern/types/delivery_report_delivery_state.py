

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeliveryReportDeliveryState(enum.StrEnum):
    """
    ~
    """

    DELIVERED = "DELIVERED"
    UNSENT_OPTED_OUT_GLOBAL = "UNSENT_OPTED_OUT_GLOBAL"
    UNSENT_OPTED_OUT_LOCAL = "UNSENT_OPTED_OUT_LOCAL"
    UNSENT_NO_CREDITS = "UNSENT_NO_CREDITS"
    GATEWAY_REJECTED = "GATEWAY_REJECTED"
    CARRIER_REJECTED = "CARRIER_REJECTED"
    NOT_DELIVERED = "NOT_DELIVERED"
    UNSENT_INVALID_NUMBER = "UNSENT_INVALID_NUMBER"
    UNSENT_BAD_DATA = "UNSENT_BAD_DATA"
    UNSENT_FORCE_STOPPED = "UNSENT_FORCE_STOPPED"
    UNSENT_PERIOD_LIMIT = "UNSENT_PERIOD_LIMIT"
    UNSENT_INTERNATIONAL = "UNSENT_INTERNATIONAL"
    UNSENT_INVALID_TIMEZONE_OR_DNC = "UNSENT_INVALID_TIMEZONE_OR_DNC"
    UNSENT_ALREADY_SCRUBBED = "UNSENT_ALREADY_SCRUBBED"
    UNSENT_SYSTEM_ERROR = "UNSENT_SYSTEM_ERROR"
    UNSENT_NO_WIRELESS_CARRIER = "UNSENT_NO_WIRELESS_CARRIER"
    UNSENT_MESSAGE_TOO_LONG = "UNSENT_MESSAGE_TOO_LONG"
    UNSENT_MESSAGE_BLOCKED = "UNSENT_MESSAGE_BLOCKED"
    UNSENT_QUEUE_LIMIT_REACHED = "UNSENT_QUEUE_LIMIT_REACHED"
    UNSENT_TOKEN_LIMIT_REACHED = "UNSENT_TOKEN_LIMIT_REACHED"
    UNSENT_TIME_LIMIT_REACHED = "UNSENT_TIME_LIMIT_REACHED"
    UNSENT_SCHEDULER_CAPACITY_EXCEEDED = "UNSENT_SCHEDULER_CAPACITY_EXCEEDED"
    SPAM_DETECTED = "SPAM_DETECTED"
    UNSENT_NO_GATEWAY = "UNSENT_NO_GATEWAY"
    UNSENT_DAILY_LIMIT_REACHED = "UNSENT_DAILY_LIMIT_REACHED"
    ORIGINATED = "ORIGINATED"
    SUBMITTED = "SUBMITTED"
    FORWARDED = "FORWARDED"
    NOT_GIVEN = "NOT_GIVEN"
    UNKNOWN = "UNKNOWN"
    RETRY_MMS_AS_SMS = "RETRY_MMS_AS_SMS"
    QUEUED = "QUEUED"
    QUEUED_TRANSCODE = "QUEUED_TRANSCODE"
    ORIGINAL = "ORIGINAL"
    DUPE = "DUPE"
    TRUNCATED = "TRUNCATED"
    REQUEUED_RATE_LIMITED = "REQUEUED_RATE_LIMITED"
    BUFFERED = "BUFFERED"
    RATE_LIMIT_EXCEEDED = "RATE_LIMIT_EXCEEDED"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"
    SEND_MMS_AS_SMS = "SEND_MMS_AS_SMS"
    REQUEUED_RECOVERABLE_ERROR = "REQUEUED_RECOVERABLE_ERROR"
    SEND_WITH_ADDITIONAL_SPID = "SEND_WITH_ADDITIONAL_SPID"
    UNSENT_FREE_TRIAL = "UNSENT_FREE_TRIAL"

    def visit(
        self,
        delivered: typing.Callable[[], T_Result],
        unsent_opted_out_global: typing.Callable[[], T_Result],
        unsent_opted_out_local: typing.Callable[[], T_Result],
        unsent_no_credits: typing.Callable[[], T_Result],
        gateway_rejected: typing.Callable[[], T_Result],
        carrier_rejected: typing.Callable[[], T_Result],
        not_delivered: typing.Callable[[], T_Result],
        unsent_invalid_number: typing.Callable[[], T_Result],
        unsent_bad_data: typing.Callable[[], T_Result],
        unsent_force_stopped: typing.Callable[[], T_Result],
        unsent_period_limit: typing.Callable[[], T_Result],
        unsent_international: typing.Callable[[], T_Result],
        unsent_invalid_timezone_or_dnc: typing.Callable[[], T_Result],
        unsent_already_scrubbed: typing.Callable[[], T_Result],
        unsent_system_error: typing.Callable[[], T_Result],
        unsent_no_wireless_carrier: typing.Callable[[], T_Result],
        unsent_message_too_long: typing.Callable[[], T_Result],
        unsent_message_blocked: typing.Callable[[], T_Result],
        unsent_queue_limit_reached: typing.Callable[[], T_Result],
        unsent_token_limit_reached: typing.Callable[[], T_Result],
        unsent_time_limit_reached: typing.Callable[[], T_Result],
        unsent_scheduler_capacity_exceeded: typing.Callable[[], T_Result],
        spam_detected: typing.Callable[[], T_Result],
        unsent_no_gateway: typing.Callable[[], T_Result],
        unsent_daily_limit_reached: typing.Callable[[], T_Result],
        originated: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        forwarded: typing.Callable[[], T_Result],
        not_given: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        retry_mms_as_sms: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        queued_transcode: typing.Callable[[], T_Result],
        original: typing.Callable[[], T_Result],
        dupe: typing.Callable[[], T_Result],
        truncated: typing.Callable[[], T_Result],
        requeued_rate_limited: typing.Callable[[], T_Result],
        buffered: typing.Callable[[], T_Result],
        rate_limit_exceeded: typing.Callable[[], T_Result],
        service_unavailable: typing.Callable[[], T_Result],
        send_mms_as_sms: typing.Callable[[], T_Result],
        requeued_recoverable_error: typing.Callable[[], T_Result],
        send_with_additional_spid: typing.Callable[[], T_Result],
        unsent_free_trial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeliveryReportDeliveryState.DELIVERED:
            return delivered()
        if self is DeliveryReportDeliveryState.UNSENT_OPTED_OUT_GLOBAL:
            return unsent_opted_out_global()
        if self is DeliveryReportDeliveryState.UNSENT_OPTED_OUT_LOCAL:
            return unsent_opted_out_local()
        if self is DeliveryReportDeliveryState.UNSENT_NO_CREDITS:
            return unsent_no_credits()
        if self is DeliveryReportDeliveryState.GATEWAY_REJECTED:
            return gateway_rejected()
        if self is DeliveryReportDeliveryState.CARRIER_REJECTED:
            return carrier_rejected()
        if self is DeliveryReportDeliveryState.NOT_DELIVERED:
            return not_delivered()
        if self is DeliveryReportDeliveryState.UNSENT_INVALID_NUMBER:
            return unsent_invalid_number()
        if self is DeliveryReportDeliveryState.UNSENT_BAD_DATA:
            return unsent_bad_data()
        if self is DeliveryReportDeliveryState.UNSENT_FORCE_STOPPED:
            return unsent_force_stopped()
        if self is DeliveryReportDeliveryState.UNSENT_PERIOD_LIMIT:
            return unsent_period_limit()
        if self is DeliveryReportDeliveryState.UNSENT_INTERNATIONAL:
            return unsent_international()
        if self is DeliveryReportDeliveryState.UNSENT_INVALID_TIMEZONE_OR_DNC:
            return unsent_invalid_timezone_or_dnc()
        if self is DeliveryReportDeliveryState.UNSENT_ALREADY_SCRUBBED:
            return unsent_already_scrubbed()
        if self is DeliveryReportDeliveryState.UNSENT_SYSTEM_ERROR:
            return unsent_system_error()
        if self is DeliveryReportDeliveryState.UNSENT_NO_WIRELESS_CARRIER:
            return unsent_no_wireless_carrier()
        if self is DeliveryReportDeliveryState.UNSENT_MESSAGE_TOO_LONG:
            return unsent_message_too_long()
        if self is DeliveryReportDeliveryState.UNSENT_MESSAGE_BLOCKED:
            return unsent_message_blocked()
        if self is DeliveryReportDeliveryState.UNSENT_QUEUE_LIMIT_REACHED:
            return unsent_queue_limit_reached()
        if self is DeliveryReportDeliveryState.UNSENT_TOKEN_LIMIT_REACHED:
            return unsent_token_limit_reached()
        if self is DeliveryReportDeliveryState.UNSENT_TIME_LIMIT_REACHED:
            return unsent_time_limit_reached()
        if self is DeliveryReportDeliveryState.UNSENT_SCHEDULER_CAPACITY_EXCEEDED:
            return unsent_scheduler_capacity_exceeded()
        if self is DeliveryReportDeliveryState.SPAM_DETECTED:
            return spam_detected()
        if self is DeliveryReportDeliveryState.UNSENT_NO_GATEWAY:
            return unsent_no_gateway()
        if self is DeliveryReportDeliveryState.UNSENT_DAILY_LIMIT_REACHED:
            return unsent_daily_limit_reached()
        if self is DeliveryReportDeliveryState.ORIGINATED:
            return originated()
        if self is DeliveryReportDeliveryState.SUBMITTED:
            return submitted()
        if self is DeliveryReportDeliveryState.FORWARDED:
            return forwarded()
        if self is DeliveryReportDeliveryState.NOT_GIVEN:
            return not_given()
        if self is DeliveryReportDeliveryState.UNKNOWN:
            return unknown()
        if self is DeliveryReportDeliveryState.RETRY_MMS_AS_SMS:
            return retry_mms_as_sms()
        if self is DeliveryReportDeliveryState.QUEUED:
            return queued()
        if self is DeliveryReportDeliveryState.QUEUED_TRANSCODE:
            return queued_transcode()
        if self is DeliveryReportDeliveryState.ORIGINAL:
            return original()
        if self is DeliveryReportDeliveryState.DUPE:
            return dupe()
        if self is DeliveryReportDeliveryState.TRUNCATED:
            return truncated()
        if self is DeliveryReportDeliveryState.REQUEUED_RATE_LIMITED:
            return requeued_rate_limited()
        if self is DeliveryReportDeliveryState.BUFFERED:
            return buffered()
        if self is DeliveryReportDeliveryState.RATE_LIMIT_EXCEEDED:
            return rate_limit_exceeded()
        if self is DeliveryReportDeliveryState.SERVICE_UNAVAILABLE:
            return service_unavailable()
        if self is DeliveryReportDeliveryState.SEND_MMS_AS_SMS:
            return send_mms_as_sms()
        if self is DeliveryReportDeliveryState.REQUEUED_RECOVERABLE_ERROR:
            return requeued_recoverable_error()
        if self is DeliveryReportDeliveryState.SEND_WITH_ADDITIONAL_SPID:
            return send_with_additional_spid()
        if self is DeliveryReportDeliveryState.UNSENT_FREE_TRIAL:
            return unsent_free_trial()
