

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSignInMethodMethod(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    NOT_ALLOWED = "NOT_ALLOWED"
    PHONE_APP = "PHONE_APP"
    ON_DEVICE_MENU = "ON_DEVICE_MENU"
    WEB_APP = "WEB_APP"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        not_allowed: typing.Callable[[], T_Result],
        phone_app: typing.Callable[[], T_Result],
        on_device_menu: typing.Callable[[], T_Result],
        web_app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSignInMethodMethod.UNSPECIFIED:
            return unspecified()
        if self is AssistantApiSignInMethodMethod.NOT_ALLOWED:
            return not_allowed()
        if self is AssistantApiSignInMethodMethod.PHONE_APP:
            return phone_app()
        if self is AssistantApiSignInMethodMethod.ON_DEVICE_MENU:
            return on_device_menu()
        if self is AssistantApiSignInMethodMethod.WEB_APP:
            return web_app()
