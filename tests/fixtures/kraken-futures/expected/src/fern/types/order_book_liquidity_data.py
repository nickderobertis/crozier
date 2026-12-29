

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OrderBookLiquidityData(UniversalBaseModel):
    liquidity005: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_005"),
        pydantic.Field(alias="liquidity_005", description="Array of liquidity values at 0.05"),
    ]
    """
    Array of liquidity values at 0.05
    """

    liquidity01: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_01"),
        pydantic.Field(alias="liquidity_01", description="Array of liquidity values at 0.1"),
    ]
    """
    Array of liquidity values at 0.1
    """

    liquidity025: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_025"),
        pydantic.Field(alias="liquidity_025", description="Array of liquidity values at 0.25"),
    ]
    """
    Array of liquidity values at 0.25
    """

    liquidity05: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_05"),
        pydantic.Field(alias="liquidity_05", description="Array of liquidity values at 0.5"),
    ]
    """
    Array of liquidity values at 0.5
    """

    liquidity10: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_10"),
        pydantic.Field(alias="liquidity_10", description="Array of liquidity values at 1.0"),
    ]
    """
    Array of liquidity values at 1.0
    """

    liquidity100: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="liquidity_100"),
        pydantic.Field(alias="liquidity_100", description="Array of liquidity values at 10.0"),
    ]
    """
    Array of liquidity values at 10.0
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
