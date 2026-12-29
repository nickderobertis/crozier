

import typing

from .order_book_liquidity_data import OrderBookLiquidityData
from .order_book_matrics import OrderBookMatrics
from .order_book_slippage_data import OrderBookSlippageData
from .order_book_spread_data import OrderBookSpreadData

OrderBookDataAsk = typing.Union[OrderBookSpreadData, OrderBookLiquidityData, OrderBookSlippageData, OrderBookMatrics]
