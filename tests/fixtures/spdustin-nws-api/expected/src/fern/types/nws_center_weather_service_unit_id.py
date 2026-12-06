

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsCenterWeatherServiceUnitId(enum.StrEnum):
    """
    Three-letter identifier for a Center Weather Service Unit (CWSU).
    """

    ZAB = "ZAB"
    ZAN = "ZAN"
    ZAU = "ZAU"
    ZBW = "ZBW"
    ZDC = "ZDC"
    ZDV = "ZDV"
    ZFA = "ZFA"
    ZFW = "ZFW"
    ZHU = "ZHU"
    ZID = "ZID"
    ZJX = "ZJX"
    ZKC = "ZKC"
    ZLA = "ZLA"
    ZLC = "ZLC"
    ZMA = "ZMA"
    ZME = "ZME"
    ZMP = "ZMP"
    ZNY = "ZNY"
    ZOA = "ZOA"
    ZOB = "ZOB"
    ZSE = "ZSE"
    ZTL = "ZTL"

    def visit(
        self,
        zab: typing.Callable[[], T_Result],
        zan: typing.Callable[[], T_Result],
        zau: typing.Callable[[], T_Result],
        zbw: typing.Callable[[], T_Result],
        zdc: typing.Callable[[], T_Result],
        zdv: typing.Callable[[], T_Result],
        zfa: typing.Callable[[], T_Result],
        zfw: typing.Callable[[], T_Result],
        zhu: typing.Callable[[], T_Result],
        zid: typing.Callable[[], T_Result],
        zjx: typing.Callable[[], T_Result],
        zkc: typing.Callable[[], T_Result],
        zla: typing.Callable[[], T_Result],
        zlc: typing.Callable[[], T_Result],
        zma: typing.Callable[[], T_Result],
        zme: typing.Callable[[], T_Result],
        zmp: typing.Callable[[], T_Result],
        zny: typing.Callable[[], T_Result],
        zoa: typing.Callable[[], T_Result],
        zob: typing.Callable[[], T_Result],
        zse: typing.Callable[[], T_Result],
        ztl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NwsCenterWeatherServiceUnitId.ZAB:
            return zab()
        if self is NwsCenterWeatherServiceUnitId.ZAN:
            return zan()
        if self is NwsCenterWeatherServiceUnitId.ZAU:
            return zau()
        if self is NwsCenterWeatherServiceUnitId.ZBW:
            return zbw()
        if self is NwsCenterWeatherServiceUnitId.ZDC:
            return zdc()
        if self is NwsCenterWeatherServiceUnitId.ZDV:
            return zdv()
        if self is NwsCenterWeatherServiceUnitId.ZFA:
            return zfa()
        if self is NwsCenterWeatherServiceUnitId.ZFW:
            return zfw()
        if self is NwsCenterWeatherServiceUnitId.ZHU:
            return zhu()
        if self is NwsCenterWeatherServiceUnitId.ZID:
            return zid()
        if self is NwsCenterWeatherServiceUnitId.ZJX:
            return zjx()
        if self is NwsCenterWeatherServiceUnitId.ZKC:
            return zkc()
        if self is NwsCenterWeatherServiceUnitId.ZLA:
            return zla()
        if self is NwsCenterWeatherServiceUnitId.ZLC:
            return zlc()
        if self is NwsCenterWeatherServiceUnitId.ZMA:
            return zma()
        if self is NwsCenterWeatherServiceUnitId.ZME:
            return zme()
        if self is NwsCenterWeatherServiceUnitId.ZMP:
            return zmp()
        if self is NwsCenterWeatherServiceUnitId.ZNY:
            return zny()
        if self is NwsCenterWeatherServiceUnitId.ZOA:
            return zoa()
        if self is NwsCenterWeatherServiceUnitId.ZOB:
            return zob()
        if self is NwsCenterWeatherServiceUnitId.ZSE:
            return zse()
        if self is NwsCenterWeatherServiceUnitId.ZTL:
            return ztl()
