

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CastDeviceKind(enum.StrEnum):
    DLNA = "dlna"
    HOME_ASSISTANT = "home-assistant"
    GOOGLE_CAST_HA = "google-cast-ha"

    def visit(
        self,
        dlna: typing.Callable[[], T_Result],
        home_assistant: typing.Callable[[], T_Result],
        google_cast_ha: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CastDeviceKind.DLNA:
            return dlna()
        if self is CastDeviceKind.HOME_ASSISTANT:
            return home_assistant()
        if self is CastDeviceKind.GOOGLE_CAST_HA:
            return google_cast_ha()
