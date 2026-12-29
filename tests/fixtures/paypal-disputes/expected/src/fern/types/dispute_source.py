

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeSource(enum.StrEnum):
    """
    The dispute source through which customer initiated the dispute.
    """

    EMAIL = "EMAIL"
    WEB = "WEB"
    CHAT = "CHAT"
    IVR = "IVR"
    PHONE = "PHONE"
    MOBILE_APP = "MOBILE_APP"
    MOBILE_WEB = "MOBILE_WEB"
    API = "API"

    def visit(
        self,
        email: typing.Callable[[], T_Result],
        web: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
        ivr: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        mobile_app: typing.Callable[[], T_Result],
        mobile_web: typing.Callable[[], T_Result],
        api: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeSource.EMAIL:
            return email()
        if self is DisputeSource.WEB:
            return web()
        if self is DisputeSource.CHAT:
            return chat()
        if self is DisputeSource.IVR:
            return ivr()
        if self is DisputeSource.PHONE:
            return phone()
        if self is DisputeSource.MOBILE_APP:
            return mobile_app()
        if self is DisputeSource.MOBILE_WEB:
            return mobile_web()
        if self is DisputeSource.API:
            return api()
