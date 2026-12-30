

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus(enum.StrEnum):
    """
    Cast linking status for ATV surfaces. This is derived from error messages returned from Cast Orchestration Server and will be used for data profiling only(go/katniss-settings-dashboard).
    """

    NOT_SET = "NOT_SET"
    SUCCEED = "SUCCEED"
    DEVICE_CONFLICT = "DEVICE_CONFLICT"
    DEVICE_NAME_EMPTY = "DEVICE_NAME_EMPTY"
    CLIENT_ID_MISSING_TAG = "CLIENT_ID_MISSING_TAG"
    INVALID_DEVICE_ID = "INVALID_DEVICE_ID"
    DATA_SYNC_THROTTLED = "DATA_SYNC_THROTTLED"
    CREATE_ROBOT_ACCOUNT_FAILED = "CREATE_ROBOT_ACCOUNT_FAILED"
    UNAUTHORIZED_CLIENT = "UNAUTHORIZED_CLIENT"
    OTHER_ERROR = "OTHER_ERROR"

    def visit(
        self,
        not_set: typing.Callable[[], T_Result],
        succeed: typing.Callable[[], T_Result],
        device_conflict: typing.Callable[[], T_Result],
        device_name_empty: typing.Callable[[], T_Result],
        client_id_missing_tag: typing.Callable[[], T_Result],
        invalid_device_id: typing.Callable[[], T_Result],
        data_sync_throttled: typing.Callable[[], T_Result],
        create_robot_account_failed: typing.Callable[[], T_Result],
        unauthorized_client: typing.Callable[[], T_Result],
        other_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.NOT_SET:
            return not_set()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.SUCCEED:
            return succeed()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.DEVICE_CONFLICT:
            return device_conflict()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.DEVICE_NAME_EMPTY:
            return device_name_empty()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.CLIENT_ID_MISSING_TAG:
            return client_id_missing_tag()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.INVALID_DEVICE_ID:
            return invalid_device_id()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.DATA_SYNC_THROTTLED:
            return data_sync_throttled()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.CREATE_ROBOT_ACCOUNT_FAILED:
            return create_robot_account_failed()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.UNAUTHORIZED_CLIENT:
            return unauthorized_client()
        if self is AssistantApiCastAssistantSettingLinkingResultCastLinkingStatus.OTHER_ERROR:
            return other_error()
