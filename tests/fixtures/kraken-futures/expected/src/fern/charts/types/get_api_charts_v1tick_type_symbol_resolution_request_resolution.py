

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1TickTypeSymbolResolutionRequestResolution(enum.StrEnum):
    ONE_M = "1m"
    FIVE_M = "5m"
    FIFTEEN_M = "15m"
    THIRTY_M = "30m"
    ONE_H = "1h"
    FOUR_H = "4h"
    TWELVE_H = "12h"
    ONE_W = "1w"
    ONE_D = "1d"

    def visit(
        self,
        one_m: typing.Callable[[], T_Result],
        five_m: typing.Callable[[], T_Result],
        fifteen_m: typing.Callable[[], T_Result],
        thirty_m: typing.Callable[[], T_Result],
        one_h: typing.Callable[[], T_Result],
        four_h: typing.Callable[[], T_Result],
        twelve_h: typing.Callable[[], T_Result],
        one_w: typing.Callable[[], T_Result],
        one_d: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_M:
            return one_m()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.FIVE_M:
            return five_m()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.FIFTEEN_M:
            return fifteen_m()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.THIRTY_M:
            return thirty_m()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_H:
            return one_h()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.FOUR_H:
            return four_h()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.TWELVE_H:
            return twelve_h()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_W:
            return one_w()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestResolution.ONE_D:
            return one_d()
