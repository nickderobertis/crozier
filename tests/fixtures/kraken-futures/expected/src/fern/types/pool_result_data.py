

import typing

from .analytics_cvd_data import AnalyticsCvdData
from .analytics_future_data import AnalyticsFutureData
from .analytics_liquidity_pool import AnalyticsLiquidityPool
from .analytics_top_trader import AnalyticsTopTrader
from .mod1 import Mod1
from .order_book_data import OrderBookData
from .positions import Positions

PoolResultData = typing.Union[
    Mod1, Positions, OrderBookData, AnalyticsCvdData, AnalyticsTopTrader, AnalyticsLiquidityPool, AnalyticsFutureData
]
