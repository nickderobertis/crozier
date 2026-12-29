

import typing

from .ae_jwe import AeJwe
from .ae_product_finance_rates import AeProductFinanceRates

CbuaeProductFinanceRates = typing.Union[AeProductFinanceRates, AeJwe]
