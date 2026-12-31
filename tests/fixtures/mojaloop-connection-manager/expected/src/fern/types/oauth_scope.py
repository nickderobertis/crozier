

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    PTA = "pta"
    """
    Portal Technical Administrator
    """

    MTA = "mta"
    """
    Mojabox Technical Administrator
    """

    EVERYONE = "everyone"
    """
    All logged in users
    """

    def visit(
        self,
        pta: typing.Callable[[], T_Result],
        mta: typing.Callable[[], T_Result],
        everyone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.PTA:
            return pta()
        if self is OauthScope.MTA:
            return mta()
        if self is OauthScope.EVERYONE:
            return everyone()
