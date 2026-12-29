

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .retail_margin import RetailMargin


class InstrumentItems(UniversalBaseModel):
    symbol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The symbol of the futures contract.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of contract.
    """

    underlying: typing.Optional[str] = pydantic.Field(default=None)
    """
    The underlying asset for the futures contract.
    """

    tick_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="tickSize"),
        pydantic.Field(alias="tickSize", description="The minimum price increment for the contract."),
    ] = None
    """
    The minimum price increment for the contract.
    """

    contract_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contractSize"),
        pydantic.Field(alias="contractSize", description="The size of one contract."),
    ] = None
    """
    The size of one contract.
    """

    tradeable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the contract is tradeable.
    """

    impact_mid_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="impactMidSize"),
        pydantic.Field(alias="impactMidSize", description="The size used for calculating impact on the mid price."),
    ] = None
    """
    The size used for calculating impact on the mid price.
    """

    max_position_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxPositionSize"),
        pydantic.Field(alias="maxPositionSize", description="The maximum position size allowed."),
    ] = None
    """
    The maximum position size allowed.
    """

    opening_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="openingDate"),
        pydantic.Field(alias="openingDate", description="The date the contract opens for trading."),
    ] = None
    """
    The date the contract opens for trading.
    """

    margin_levels: typing_extensions.Annotated[
        typing.Optional[typing.List[RetailMargin]],
        FieldMetadata(alias="marginLevels"),
        pydantic.Field(alias="marginLevels", description="The margin requirements for different contract sizes."),
    ] = None
    """
    The margin requirements for different contract sizes.
    """

    funding_rate_coefficient: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="fundingRateCoefficient"),
        pydantic.Field(alias="fundingRateCoefficient", description="The coefficient used to calculate funding rates."),
    ] = None
    """
    The coefficient used to calculate funding rates.
    """

    max_relative_funding_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxRelativeFundingRate"),
        pydantic.Field(alias="maxRelativeFundingRate", description="The maximum relative funding rate."),
    ] = None
    """
    The maximum relative funding rate.
    """

    isin: typing.Optional[str] = pydantic.Field(default=None)
    """
    The International Securities Identification Number (ISIN).
    """

    contract_value_trade_precision: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contractValueTradePrecision"),
        pydantic.Field(alias="contractValueTradePrecision", description="The trade precision for the contract value."),
    ] = None
    """
    The trade precision for the contract value.
    """

    post_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="postOnly"),
        pydantic.Field(alias="postOnly", description="Whether the contract only accepts post-only orders."),
    ] = None
    """
    Whether the contract only accepts post-only orders.
    """

    fee_schedule_uid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="feeScheduleUid"),
        pydantic.Field(alias="feeScheduleUid", description="The UID of the fee schedule."),
    ] = None
    """
    The UID of the fee schedule.
    """

    retail_margin_levels: typing_extensions.Annotated[
        typing.Optional[typing.List[RetailMargin]],
        FieldMetadata(alias="retailMarginLevels"),
        pydantic.Field(alias="retailMarginLevels", description="The margin levels for retail traders."),
    ] = None
    """
    The margin levels for retail traders.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    The category of the futures contract.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of tags associated with the contract.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
