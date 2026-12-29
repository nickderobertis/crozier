

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NewConsentAuthorizationChannel(enum.StrEnum):
    APP = "App"
    WEB = "Web"

    def visit(self, app: typing.Callable[[], T_Result], web: typing.Callable[[], T_Result]) -> T_Result:
        if self is NewConsentAuthorizationChannel.APP:
            return app()
        if self is NewConsentAuthorizationChannel.WEB:
            return web()
