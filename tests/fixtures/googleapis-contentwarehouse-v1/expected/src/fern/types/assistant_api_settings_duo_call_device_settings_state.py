

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDuoCallDeviceSettingsState(enum.StrEnum):
    """
    The call state of the device (i.e. whether a Duo call account has been setup on the device).
    """

    UNKNOWN_LINK_STATE = "UNKNOWN_LINK_STATE"
    NOT_LINKED = "NOT_LINKED"
    LINKED = "LINKED"
    LINKED_WAITING = "LINKED_WAITING"
    LINK_ERROR = "LINK_ERROR"

    def visit(
        self,
        unknown_link_state: typing.Callable[[], T_Result],
        not_linked: typing.Callable[[], T_Result],
        linked: typing.Callable[[], T_Result],
        linked_waiting: typing.Callable[[], T_Result],
        link_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDuoCallDeviceSettingsState.UNKNOWN_LINK_STATE:
            return unknown_link_state()
        if self is AssistantApiSettingsDuoCallDeviceSettingsState.NOT_LINKED:
            return not_linked()
        if self is AssistantApiSettingsDuoCallDeviceSettingsState.LINKED:
            return linked()
        if self is AssistantApiSettingsDuoCallDeviceSettingsState.LINKED_WAITING:
            return linked_waiting()
        if self is AssistantApiSettingsDuoCallDeviceSettingsState.LINK_ERROR:
            return link_error()
