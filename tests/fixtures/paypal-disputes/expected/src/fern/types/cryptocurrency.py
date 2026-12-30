

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cryptocurrency_decimals import CryptocurrencyDecimals
from .cryptocurrency_quantity import CryptocurrencyQuantity
from .cryptocurrency_subunits_quantity import CryptocurrencySubunitsQuantity
from .cryptocurrency_symbol import CryptocurrencySymbol


class Cryptocurrency(UniversalBaseModel):
    """
    The details needed to represent a specific cryptocurrency balance, such as its symbol and quantity.
    """

    asset_symbol: CryptocurrencySymbol
    quantity: CryptocurrencyQuantity
    quantity_in_subunits: typing.Optional[CryptocurrencySubunitsQuantity] = None
    decimals: typing.Optional[CryptocurrencyDecimals] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
