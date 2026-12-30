

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationAuthenticationChannel(enum.StrEnum):
    """
    Channel on which the User was authenticated
    """

    APP = "App"
    WEB = "Web"

    def visit(self, app: typing.Callable[[], T_Result], web: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationAuthenticationChannel.APP:
            return app()
        if self is AeDebtorIndicatorsAuthenticationAuthenticationChannel.WEB:
            return web()
