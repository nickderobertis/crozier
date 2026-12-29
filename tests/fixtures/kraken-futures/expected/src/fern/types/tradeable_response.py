

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tradeable_response_price_dislocation_direction import TradeableResponsePriceDislocationDirection


class TradeableResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverTime"), pydantic.Field(alias="serverTime")
    ] = None
    result: typing.Optional[str] = None
    tradeable: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicates if the market is tradeable.
    """

    is_experiencing_dislocation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExperiencingDislocation"),
        pydantic.Field(
            alias="isExperiencingDislocation", description="Indicates if the market is experiencing price dislocation."
        ),
    ] = None
    """
    Indicates if the market is experiencing price dislocation.
    """

    price_dislocation_direction: typing_extensions.Annotated[
        typing.Optional[TradeableResponsePriceDislocationDirection],
        FieldMetadata(alias="priceDislocationDirection"),
        pydantic.Field(alias="priceDislocationDirection", description="The direction of the price dislocation."),
    ] = None
    """
    The direction of the price dislocation.
    """

    is_experiencing_extreme_volatility: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExperiencingExtremeVolatility"),
        pydantic.Field(
            alias="isExperiencingExtremeVolatility",
            description="Indicates if the market is experiencing extreme volatility.",
        ),
    ] = None
    """
    Indicates if the market is experiencing extreme volatility.
    """

    extreme_volatility_initial_margin_multiplier: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="extremeVolatilityInitialMarginMultiplier"),
        pydantic.Field(
            alias="extremeVolatilityInitialMarginMultiplier",
            description="Multiplier applied to initial margin due to extreme volatility.",
        ),
    ] = None
    """
    Multiplier applied to initial margin due to extreme volatility.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
