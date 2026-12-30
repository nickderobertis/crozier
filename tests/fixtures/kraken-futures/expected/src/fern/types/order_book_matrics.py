

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OrderBookMatrics(UniversalBaseModel):
    slippage1k: typing.List[float] = pydantic.Field()
    """
    Array of slippage values for 1,000 units
    """

    slippage10k: typing.List[float] = pydantic.Field()
    """
    Array of slippage values for 10,000 units
    """

    slippage100k: typing.List[float] = pydantic.Field()
    """
    Array of slippage values for 100,000 units
    """

    slippage1m: typing.List[float] = pydantic.Field()
    """
    Array of slippage values for 1,000,000 units
    """

    best_price: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="bestPrice"),
        pydantic.Field(alias="bestPrice", description="Array of best prices available"),
    ]
    """
    Array of best prices available
    """

    liquidity005: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 0.05
    """

    liquidity01: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 0.1
    """

    liquidity025: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 0.25
    """

    liquidity05: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 0.5
    """

    liquidity10: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 1
    """

    liquidity100: typing.List[float] = pydantic.Field()
    """
    Array of liquidity values at 10
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
