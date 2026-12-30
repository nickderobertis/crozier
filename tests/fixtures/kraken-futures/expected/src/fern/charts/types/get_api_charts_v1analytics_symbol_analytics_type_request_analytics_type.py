

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType(enum.StrEnum):
    OPEN_INTEREST = "open-interest"
    AGGRESSOR_DIFFERENTIAL = "aggressor-differential"
    TRADE_VOLUME = "trade-volume"
    TRADE_COUNT = "trade-count"
    LIQUIDATION_VOLUME = "liquidation-volume"
    ROLLING_VOLATILITY = "rolling-volatility"
    LONG_SHORT_RATIO = "long-short-ratio"
    LONG_SHORT_INFO = "long-short-info"
    CVD = "cvd"
    TOP_TRADERS = "top-traders"
    ORDERBOOK = "orderbook"
    SPREADS = "spreads"
    LIQUIDITY = "liquidity"
    SLIPPAGE = "slippage"
    FUTURE_BASIS = "future-basis"

    def visit(
        self,
        open_interest: typing.Callable[[], T_Result],
        aggressor_differential: typing.Callable[[], T_Result],
        trade_volume: typing.Callable[[], T_Result],
        trade_count: typing.Callable[[], T_Result],
        liquidation_volume: typing.Callable[[], T_Result],
        rolling_volatility: typing.Callable[[], T_Result],
        long_short_ratio: typing.Callable[[], T_Result],
        long_short_info: typing.Callable[[], T_Result],
        cvd: typing.Callable[[], T_Result],
        top_traders: typing.Callable[[], T_Result],
        orderbook: typing.Callable[[], T_Result],
        spreads: typing.Callable[[], T_Result],
        liquidity: typing.Callable[[], T_Result],
        slippage: typing.Callable[[], T_Result],
        future_basis: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.OPEN_INTEREST:
            return open_interest()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.AGGRESSOR_DIFFERENTIAL:
            return aggressor_differential()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.TRADE_VOLUME:
            return trade_volume()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.TRADE_COUNT:
            return trade_count()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.LIQUIDATION_VOLUME:
            return liquidation_volume()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.ROLLING_VOLATILITY:
            return rolling_volatility()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.LONG_SHORT_RATIO:
            return long_short_ratio()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.LONG_SHORT_INFO:
            return long_short_info()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.CVD:
            return cvd()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.TOP_TRADERS:
            return top_traders()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.ORDERBOOK:
            return orderbook()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.SPREADS:
            return spreads()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.LIQUIDITY:
            return liquidity()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.SLIPPAGE:
            return slippage()
        if self is GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType.FUTURE_BASIS:
            return future_basis()
