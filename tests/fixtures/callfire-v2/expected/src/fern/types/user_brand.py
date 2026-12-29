

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserBrand(enum.StrEnum):
    """
    ~
    """

    EZTEXTING = "EZTEXTING"
    CLUBTEXTING = "CLUBTEXTING"
    GROUPTEXTING = "GROUPTEXTING"
    TELLMYCELL = "TELLMYCELL"
    EZ = "EZ"
    CALLFIRE = "CALLFIRE"
    TESLA = "TESLA"

    def visit(
        self,
        eztexting: typing.Callable[[], T_Result],
        clubtexting: typing.Callable[[], T_Result],
        grouptexting: typing.Callable[[], T_Result],
        tellmycell: typing.Callable[[], T_Result],
        ez: typing.Callable[[], T_Result],
        callfire: typing.Callable[[], T_Result],
        tesla: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserBrand.EZTEXTING:
            return eztexting()
        if self is UserBrand.CLUBTEXTING:
            return clubtexting()
        if self is UserBrand.GROUPTEXTING:
            return grouptexting()
        if self is UserBrand.TELLMYCELL:
            return tellmycell()
        if self is UserBrand.EZ:
            return ez()
        if self is UserBrand.CALLFIRE:
            return callfire()
        if self is UserBrand.TESLA:
            return tesla()
